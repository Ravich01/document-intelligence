#!/usr/bin/env python3
"""Orchestrator for the Northwind App pipeline. Sequencing is plain Python, not a model.

Stages:
  1. Drafter writes draft-v1 from source + retrieved chunks.
  2. Validator (deterministic) and Pre-Reviewer (judgment, JSON) check the draft.
  3. If not Ready, the Drafter revises against the issues (max MAX_REVISIONS times).
  4. Rebrand and cleanup run as deterministic transforms.
  5. Converter emits DITA-XML, validated, with one retry.
  6. Status is set for human review. Nothing publishes automatically.

Usage:
  python src/run_pipeline.py --source 01-samples/sample-1-transcript.txt \
      --query "sign in and export a project in Northwind App" --out outputs/KB/sample-1
"""
import argparse
import json
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
for sub in ("mcp-server", "rag", "src"):
    sys.path.insert(0, str(REPO / sub))

from anthropic import Anthropic  # noqa: E402
from ingest import STORE, build as build_index  # noqa: E402
from retriever import retrieve  # noqa: E402
from transforms import dedupe_sentences, rebrand  # noqa: E402
from validate_core import load_terms, validate_dita_text, validate_draft_file  # noqa: E402

MODELS = {
    "drafter": "claude-sonnet-5-5",
    "pre_reviewer": "claude-sonnet-5-5",
    "converter": "claude-haiku-5-5",
}
MAX_REVISIONS = 2
TOP_K = 3

client = Anthropic()


def load_agent(name):
    text = (REPO / ".claude" / "agents" / f"{name}.md").read_text(encoding="utf-8")
    return text.split("---", 2)[2].strip()


def load_skill(name):
    text = (REPO / ".claude" / "skills" / name / "SKILL.md").read_text(encoding="utf-8")
    return text.split("---", 2)[2].strip()


def build_system(agent, skills):
    parts = [load_agent(agent)]
    parts += [f"## Skill: {s}\n\n{load_skill(s)}" for s in skills]
    return "\n\n".join(parts)


def call(role, system, user):
    resp = client.messages.create(
        model=MODELS[role],
        max_tokens=4000,
        system=system,
        messages=[{"role": "user", "content": user}],
    )
    return "".join(b.text for b in resp.content if b.type == "text").strip()


def strip_fences(text):
    return re.sub(r"^```(?:json|xml|markdown)?\s*|\s*```$", "", text.strip())


def parse_json(text):
    try:
        return json.loads(strip_fences(text))
    except json.JSONDecodeError:
        return {"issues": [], "notes": "Reviewer output was not valid JSON; validator result stands."}


def format_chunks(chunks):
    if not chunks:
        return "NO CHUNKS RETRIEVED. Write [MISSING INFO - NEED HUMAN] for every step the source cannot support."
    return "\n\n".join(f"[C:{c['id']}] ({c['heading']})\n{c['text']}" for c in chunks)


def run(source_path, query, out_dir):
    out_dir.mkdir(parents=True, exist_ok=True)
    if not STORE.exists():
        build_index()

    source = Path(source_path).read_text(encoding="utf-8")
    chunks = retrieve(query, top_k=TOP_K)
    chunk_block = format_chunks(chunks)
    print(f"Retrieved {len(chunks)} chunk(s): {[c['id'] for c in chunks]}")

    drafter_sys = build_system("drafter", ["doc-drafting-style", "terminology-brand-guard"])
    reviewer_sys = build_system("pre-reviewer", ["pre-review-checklist"])
    converter_sys = build_system("converter", ["dita-converter"])

    version = 1
    draft = call(
        "drafter", drafter_sys,
        f"SOURCE MATERIAL:\n{source}\n\nRETRIEVED CHUNKS:\n{chunk_block}\n\nWrite the first draft now.",
    )
    draft_path = out_dir / f"draft-v{version}.md"
    draft_path.write_text(draft, encoding="utf-8")

    rounds = []
    for attempt in range(MAX_REVISIONS + 1):
        report = validate_draft_file(draft_path)
        review = parse_json(call(
            "pre_reviewer", reviewer_sys,
            f"DRAFT:\n{draft}\n\nVALIDATOR REPORT:\n{json.dumps(report, indent=2)}\n\nReturn the JSON review only.",
        ))
        rounds.append({"draft": draft_path.name, "validator": report, "reviewer": review})
        print(f"[{draft_path.name}] score={report['score']} readiness={report['readiness']}")
        if report["readiness"] == "Ready" or attempt == MAX_REVISIONS:
            break
        version += 1
        draft = call(
            "drafter", drafter_sys,
            "REVISE the draft below. Fix ONLY the listed issues. Do not add facts that are not in the source or the chunks.\n\n"
            f"DRAFT:\n{draft}\n\nISSUES TO FIX:\n{json.dumps(review.get('issues', []), indent=2)}\n\n"
            f"RETRIEVED CHUNKS:\n{chunk_block}\n\nSOURCE MATERIAL:\n{source}\n\nOutput the full revised draft.",
        )
        draft_path = out_dir / f"draft-v{version}.md"
        draft_path.write_text(draft, encoding="utf-8")

    terms, _ = load_terms()
    branded = dedupe_sentences(rebrand(draft, terms))
    branded_path = out_dir / "draft-final-branded.md"
    branded_path.write_text(branded, encoding="utf-8")
    final = validate_draft_file(branded_path)

    dita_prompt = f"Convert this Markdown topic into one DITA topic document.\n\n{branded}"
    dita = strip_fences(call("converter", converter_sys, dita_prompt))
    dita_check = validate_dita_text(dita)
    if not dita_check["pass"]:
        dita = strip_fences(call(
            "converter", converter_sys,
            dita_prompt + f"\n\nYour previous output failed these checks: {json.dumps(dita_check)}. Return corrected XML only.",
        ))
        dita_check = validate_dita_text(dita)
    (out_dir / "draft-final.dita").write_text(dita, encoding="utf-8")

    status = "PENDING_HUMAN_APPROVAL" if final["readiness"] == "Ready" and dita_check["pass"] else "NEEDS_HUMAN_EDIT"
    report = {
        "status": status,
        "source": str(source_path),
        "query": query,
        "retrieved_chunks": [c["id"] for c in chunks],
        "rounds": rounds,
        "final_markdown": final,
        "dita": dita_check,
    }
    (out_dir / "review-report.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(f"Final: score={final['score']} readiness={final['readiness']} dita_pass={dita_check['pass']}")
    print(f"Status: {status}. Review {out_dir}/ and open a pull request. Nothing has been published.")
    return report


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--source", required=True, help="Path to the source material")
    ap.add_argument("--query", required=True, help="Retrieval query, for example 'sign in to Northwind App'")
    ap.add_argument("--out", required=True, help="Output folder for this run")
    args = ap.parse_args()
    run(args.source, args.query, Path(args.out))


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Guardrail monitor for the Drafter, the validator MCP, and the RAG index.

Three checks. Each returns pass, warn, or fail:

1. rag_freshness: the BM25 index was built from the current KB files
   (sha256 per source is stored in rag/vector-store.json by rag/ingest.py).
2. draft_claims: every number, role ID, and template code in a draft is cited
   with [KB-NN] and appears in that chunk (same rules as verify_claims).
3. drift: a claim that appears in no KB chunk at all means the draft got ahead
   of the knowledge base. It is labelled ahead_of_kb, not a plain citation error.

Run: python mcp-server/guardrail_monitor.py --draft <path> [--draft <path> ...] [--json] [--log]
Exit code 1 when overall status is fail.
"""
import argparse
import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from validate_core import (  # noqa: E402
    KB_DIR,
    KB_PATH,
    REPO,
    STORE_PATH,
    _token_in,
    split_kb_chunks,
    verify_claims_text,
)

LOG_PATH = REPO / "rag" / "guardrail-events.jsonl"
_RANK = {"pass": 0, "warn": 1, "fail": 2}


def _sha256(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def kb_sources(kb_dir=KB_DIR):
    return {p.name: _sha256(p) for p in sorted(Path(kb_dir).glob("*.md"))}


def rag_freshness(store_path=STORE_PATH, kb_dir=KB_DIR):
    """Fail when the index was built from KB text that has since changed."""
    path = Path(store_path)
    if not path.exists():
        return {
            "check": "rag_freshness",
            "status": "fail",
            "detail": "no index found; run python rag/ingest.py",
        }
    store = json.loads(path.read_text(encoding="utf-8"))
    recorded = store.get("sources")
    if recorded is None:
        return {
            "check": "rag_freshness",
            "status": "warn",
            "detail": "index has no source fingerprints (built before the monitor); run python rag/ingest.py",
        }
    current = kb_sources(kb_dir)
    changed = sorted(n for n in current if recorded.get(n) != current[n])
    removed = sorted(set(recorded) - set(current))
    if changed or removed:
        return {
            "check": "rag_freshness",
            "status": "fail",
            "changed_sources": changed,
            "removed_sources": removed,
            "detail": "index is built from older KB text; retrieval returns stale facts until python rag/ingest.py is rerun",
        }
    return {"check": "rag_freshness", "status": "pass", "sources": len(current)}


def check_draft(draft_path, kb_text):
    """Run verify_claims on one draft and label claims that the KB does not contain at all."""
    text = Path(draft_path).read_text(encoding="utf-8")
    result = verify_claims_text(text, kb_text=kb_text)
    all_kb = "\n".join(split_kb_chunks(kb_text).values())

    findings = []
    for f in result["findings"]:
        f = dict(f)
        candidates = f.get("claims") or f.get("missing") or []
        orphans = [c for c in candidates if not _token_in(c, all_kb)]
        if orphans:
            f["problem"] = "ahead_of_kb"
            f["orphan_claims"] = orphans
            f["hint"] = (
                f"{', '.join(orphans)} appears in no KB chunk. Add it to product-facts.md "
                "(and rerun rag/ingest.py) before the draft cites it, or remove the claim."
            )
        findings.append(f)

    status = "pass" if not findings else "fail"
    return {
        "check": "draft_claims",
        "draft": str(draft_path),
        "status": status,
        "claims_checked": result["claims_checked"],
        "findings": findings,
    }


def _resolve(p):
    p = Path(p)
    return p if p.is_absolute() else (REPO / p)


def run_monitor(draft_paths=(), store_path=STORE_PATH, kb_path=KB_PATH, kb_dir=KB_DIR):
    kb_text = Path(kb_path).read_text(encoding="utf-8")
    checks = [rag_freshness(store_path, kb_dir)]
    checks += [check_draft(_resolve(d), kb_text) for d in draft_paths]
    overall = max((c["status"] for c in checks), key=_RANK.__getitem__, default="pass")
    return {
        "checked_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "overall": overall,
        "checks": checks,
    }


def append_log(report, log_path=LOG_PATH):
    """Append one JSON line per monitor run. Agents' MCP calls can be traced from here."""
    Path(log_path).parent.mkdir(parents=True, exist_ok=True)
    with open(log_path, "a", encoding="utf-8") as f:
        f.write(json.dumps(report, ensure_ascii=False) + "\n")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--draft", action="append", default=[], help="draft Markdown to check (repeatable)")
    ap.add_argument("--json", action="store_true", help="print the full JSON report")
    ap.add_argument("--log", action="store_true", help=f"append the run to {LOG_PATH.name}")
    args = ap.parse_args(argv)

    report = run_monitor(args.draft)
    if args.log:
        append_log(report)
    if args.json:
        print(json.dumps(report, indent=2, ensure_ascii=False))
    else:
        print(f"overall: {report['overall']}")
        for c in report["checks"]:
            label = c.get("draft", c["check"])
            print(f"  [{c['status']}] {c['check']}: {label}")
            if c.get("detail"):
                print(f"      {c['detail']}")
            for f in c.get("findings", []):
                print(f"      line {f['line']}: {f['problem']} {f.get('orphan_claims') or f.get('missing') or ''}")
                if f.get("hint"):
                    print(f"        {f['hint']}")
    return 1 if report["overall"] == "fail" else 0


if __name__ == "__main__":
    sys.exit(main())

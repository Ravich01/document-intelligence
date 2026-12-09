#!/usr/bin/env python3
"""Release-notes module: parse the product team's HTML release notes and build KB and PMM outputs.

Inputs: 01-samples/feed-general/release-notes/*.html. Status comes from the file name:
  consolidcomplete -> Released      (verified; feeds product facts, KB, and PMM)
  consolidreview   -> In review     (not released; PMM launch brief only)
  consoliddraft    -> In draft      (not released; PMM launch brief only)
  consolismefeedback -> SME feedback (not released; PMM launch brief only)

Outputs (02-draftbase/ is the output root):
  02-draftbase/KB/draft-kb-general/draft-consolidcomplete/   draft-final.md, draft-final.dita, drafts/
  02-draftbase/PMM/01..05 *.md                      positioning, buyers guide, datasheet, battlecard, launch brief
  02-draftbase/PMM/review-report.json               deterministic pre-review for the PMM suite
Also syncs the KB-07..KB-11 chunks of 01-samples/knowledge-base/product-facts.md to the released items.
"""
import html
import json
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "mcp-server"))
sys.path.insert(0, str(REPO / "src"))

from dita import md_to_dita  # noqa: E402
from outputs import additive_update, archive_previous  # noqa: E402
from grammar_reports import propagate_to_draftbase, sync_sample_inventory  # noqa: E402
from validate_core import validate_dita_text  # noqa: E402
from validator import pmm_review  # noqa: E402
from feed_layout import SAMPLES, kb_draft_dir  # noqa: E402

RN_DIR = SAMPLES / "feed-general" / "release-notes"
KB_DIR = REPO / "01-samples" / "knowledge-base"
FACTS = KB_DIR / "product-facts.md"
DRAFTBASE = REPO / "02-draftbase"
KB_OUT = DRAFTBASE / "KB"
PMM_OUT = DRAFTBASE / "PMM"
UPDATED = "2026-12-09"

STATUS_BY_STEM = {
    "consolidcomplete": "Released",
    "consolidreview": "In review",
    "consoliddraft": "In draft",
    "consolismefeedback": "SME feedback",
}
MODULES = ["Admin Staff", "Retail", "Finance", "Customer Support", "Supply Chain"]
CHUNK_BY_MODULE = {"Admin Staff": 7, "Retail": 8, "Finance": 9, "Customer Support": 10, "Supply Chain": 11}
PILLAR_BY_MODULE = {
    "Admin Staff": "Staff lifecycle and access administration",
    "Retail": "Store and online retail operations",
    "Finance": "Finance close and revenue controls",
    "Customer Support": "Customer support triage and handoffs",
    "Supply Chain": "Supply chain visibility and control",
}
SECTION_ORDER = ["What's New", "Improvements", "Fixed Issues", "Known Issues", "Breaking Changes"]
SECTION_KEY = {
    "What's New": "new",
    "Improvements": "improved",
    "Fixed Issues": "fixed",
    "Fixed": "fixed",
    "Known Issues": "known",
    "Breaking Changes": "breaking",
}
MODULE_RE = re.compile(r"Northwind (?!App\b)(.+?) Module 26\.12 Release Notes")
LABEL_RE = re.compile(r"^(sample-\d+) (In Review|In Draft|SMEFeedback)$")
PARENS_WITH_ID = re.compile(r"\(\s*[^()]*?(?:KAN|NW)-\d+[^()]*\)")
ID_RE = re.compile(r"\b(?:KAN|NW)-\d+\b")


def html_lines(path: Path) -> list[str]:
    raw = path.read_text(encoding="utf-8", errors="replace")
    raw = re.sub(r"(?is)<(script|style).*?</\1>", "", raw)
    raw = re.sub(r"(?i)<br\s*/?>|</(p|div|li|h\d|tr)>", "\n", raw)
    text = html.unescape(re.sub(r"<[^>]+>", " ", raw))
    lines = [re.sub(r"[ \t]+", " ", l).strip() for l in text.splitlines()]
    return [l for l in lines if l]


def parse_item(line: str) -> dict | None:
    """Split 'text (audience). Action: x. ( KAN-12 )' into parts. Returns None for non-item lines."""
    clean = PARENS_WITH_ID.sub("", line).strip()
    action = re.search(r"\s*Action:\s*(.*?)\.?\s*$", clean)
    if not action:
        return None
    head = clean[: action.start()].rstrip(" .")
    audience_match = re.search(r"\(([^()]*)\)\s*$", head)
    audience = audience_match.group(1).strip() if audience_match else ""
    text = (head[: audience_match.start()] if audience_match else head).strip().rstrip(".").strip()
    return {
        "text": text,
        "audience": audience,
        "action": action.group(1).strip().rstrip(".") or "None",
        "ids": ID_RE.findall(line),
    }


def parse_file(path: Path) -> list[dict]:
    status = STATUS_BY_STEM.get(path.stem, "Unclassified")
    module, section, items = None, None, []
    for line in html_lines(path):
        header = MODULE_RE.search(line)
        label = LABEL_RE.match(line)
        if header:
            module, section = header.group(1), None
        elif label:
            module, section = f"Unassigned ({label.group(1)})", None
        elif line in SECTION_KEY or line.startswith("Changes in Review"):
            section = line if line in SECTION_KEY else "Changes in Review"
        elif "Action:" in line:
            item = parse_item(line)
            if item and module:
                items.append({
                    **item,
                    "module": module,
                    "section": section or "Unsectioned",
                    "status": status,
                    "source": path.name,
                })
    return items


def load_items() -> list[dict]:
    items = []
    for path in sorted(RN_DIR.glob("*.html")):
        items += parse_file(path)
    return items


def _norm(text: str) -> str:
    return re.sub(r"\W+", " ", text.lower()).strip()


def released_items(items: list[dict]) -> list[dict]:
    return [i for i in items if i["status"] == "Released"]


def pending_items(items: list[dict]) -> list[dict]:
    """Items in review, draft, or SME feedback that are not already in the released notes. De-duplicated."""
    released_keys = {_norm(i["text"]) for i in released_items(items)}
    seen, pending = set(), []
    for item in items:
        key = _norm(item["text"])
        if item["status"] == "Released" or key in released_keys or key in seen or not key:
            continue
        seen.add(key)
        pending.append(item)
    return pending


def _module_items(items, module, section=None):
    return [i for i in items if i["module"] == module and (section is None or SECTION_KEY.get(i["section"]) == section)]


def _bullet(item: dict, citation: str, prefix: str = "") -> str:
    audience = f" ({item['audience']})" if item["audience"] else ""
    return f"- {prefix}{item['text']}{audience}. Action: {item['action']}. [{citation}]"


def _chunk(module: str) -> str:
    return f"KB-{CHUNK_BY_MODULE[module]:02d}"


# ---------------------------------------------------------------- product facts (KB-07..KB-11)

def facts_block(released: list[dict]) -> str:
    """Regenerate the module chunks from the released notes. Text matches the source items."""
    out = []
    for module in MODULES:
        out.append(f"<!-- {_chunk(module)} -->")
        out.append(f"## {module} Module 26.12")
        out.append(f"Source: `consolidcomplete.html`, Northwind {module} Module 26.12 Release Notes.")
        for section in SECTION_ORDER:
            prefix = {"Known Issues": "Known issue: ", "Breaking Changes": "Breaking change: "}.get(section, "")
            for item in _module_items(released, module, SECTION_KEY[section]):
                audience = f" ({item['audience']})" if item["audience"] else ""
                out.append(f"- {prefix}{item['text']}{audience}. Action: {item['action']}.")
        out.append("")
    return "\n".join(out).rstrip() + "\n"


def sync_product_facts(released: list[dict]) -> bool:
    text = FACTS.read_text(encoding="utf-8")
    marker = f"<!-- {_chunk(MODULES[0])} -->"
    if marker not in text:
        raise ValueError(f"{FACTS} has no {marker} marker")
    generated = facts_block(released)
    new_text = _merge_fact_chunks(text, generated, marker)
    if new_text == text:
        return False
    FACTS.write_text(new_text, encoding="utf-8")
    mirror = DRAFTBASE / "product-facts.md"
    if mirror.exists():
        mirror_text = mirror.read_text(encoding="utf-8")
        mirror.write_text(_merge_fact_chunks(mirror_text, generated, marker), encoding="utf-8")
    return True


def _merge_fact_chunks(current: str, generated: str, first_marker: str) -> str:
    """Append new fact lines to their existing KB chunk without dropping prior facts."""
    current_prefix = current[: current.index(first_marker)]
    marker_re = re.compile(r"(?m)^<!-- (KB-\d+) -->\s*$")

    def chunks(text: str) -> dict[str, str]:
        matches = list(marker_re.finditer(text))
        result = {}
        for index, match in enumerate(matches):
            end = matches[index + 1].start() if index + 1 < len(matches) else len(text)
            result[match.group(1)] = text[match.start():end].strip()
        return result

    old_chunks = chunks(current[current.index(first_marker):])
    new_chunks = chunks(generated[generated.index(first_marker):])
    merged = dict(old_chunks)
    for chunk_id, new_chunk in new_chunks.items():
        merged[chunk_id] = additive_update(merged.get(chunk_id, ""), new_chunk).strip()
    ordered_ids = list(old_chunks)
    ordered_ids.extend(chunk_id for chunk_id in new_chunks if chunk_id not in old_chunks)
    return current_prefix + "\n\n".join(merged[chunk_id] for chunk_id in ordered_ids).rstrip() + "\n"


# ---------------------------------------------------------------- KB release-notes topic

def kb_markdown(released: list[dict]) -> str:
    lines = [
        "# Northwind App 26.12 release notes",
        "",
        "Version: 26.12",
        f"Last updated: {UPDATED}",
        "",
        "## Overview",
        "",
        "This topic lists the released changes in Northwind App 26.12 for the five modules: "
        "Admin Staff, Retail, Finance, Customer Support, and Supply Chain.",
        "",
    ]
    for module in MODULES:
        lines += [f"## {module} Module", ""]
        for section in SECTION_ORDER:
            rows = _module_items(released, module, SECTION_KEY[section])
            if not rows:
                continue
            lines += [f"### {section}", ""]
            lines += [_bullet(item, _chunk(module)) for item in rows] + [""]
    return "\n".join(lines).rstrip() + "\n"


def build_kb(released: list[dict]) -> dict:
    out = kb_draft_dir(KB_OUT, "consolidcomplete", "general")
    draft_v2 = kb_markdown(released)
    drafts_dir = out / "drafts"
    draft_v2_path = drafts_dir / "draft-v2.md"
    if draft_v2_path.exists():
        draft_v2 = additive_update(draft_v2_path.read_text(encoding="utf-8"), draft_v2)
    final_md = re.sub(r"\s*\[KB-\d+\]", "", draft_v2)
    final_path = out / "draft-final.md"
    if final_path.exists():
        final_md = additive_update(final_path.read_text(encoding="utf-8"), final_md)
    final_dita = md_to_dita(final_md)
    dita_check = validate_dita_text(final_dita)
    # Review the cited draft: the claim check needs the [KB-NN] citations that the final file strips.
    review = pmm_review(draft_v2, ("Overview",), FACTS)
    if not dita_check["pass"]:
        raise RuntimeError(f"DITA check failed for release notes: {dita_check}")

    raw = "\n".join(
        f"{item['module']} | {item['section']} | {item['text']} | {item['action']}" for item in released
    )
    raw_path = drafts_dir / "draft-v1.md"
    if raw_path.exists():
        raw = additive_update(raw_path.read_text(encoding="utf-8"), raw)
    archive_previous(out, final_md)
    drafts_dir.mkdir(parents=True, exist_ok=True)
    raw_text = raw.rstrip() + "\n"
    (drafts_dir / "draft-v1.md").write_text(raw_text, encoding="utf-8")
    (drafts_dir / "draft-v2.md").write_text(draft_v2, encoding="utf-8")
    (out / "draft-final.md").write_text(final_md, encoding="utf-8")
    (out / "draft-final.dita").write_text(final_dita, encoding="utf-8")
    report = {
        "sample": "consolidcomplete",
        "doc_type": "release-notes-topic",
        "source": "01-samples/feed-general/release-notes/consolidcomplete.html",
        "facts_source": "01-samples/knowledge-base/product-facts.md",
        "status": review["status"],
        "named_gaps": review["named_gaps"],
        "after": {"score": review["score"], "readiness": review["readiness"], "dita_well_formed": dita_check["pass"]},
        "checks": review["checks"],
        "released_items": len(released),
    }
    (out / "drafts" / "review-report.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    return report


# ---------------------------------------------------------------- PMM suite

def _pmm_positioning(released, pending):
    sections = ("Positioning statement", "Message pillars", "Proof points", "Prohibited claims")
    lines = [
        "# Northwind App 26.12: positioning and messaging house", "",
        f"Version: 1.0", f"Last updated: {UPDATED}", "",
        "## Positioning statement", "",
        "Northwind App 26.12 includes released changes for staff administration, retail operations, "
        "finance close, customer support, and supply chain. "
        + " ".join(f"[{_chunk(m)}]" for m in MODULES) + "",
        "",
        "## Message pillars", "",
    ]
    for module in MODULES:
        first = (_module_items(released, module, "new") or _module_items(released, module))[0]
        lines += [f"### {PILLAR_BY_MODULE[module]}", "",
                  f"- {module}: {first['text']}. [{_chunk(module)}]", ""]
    lines += ["## Proof points", ""]
    for module in MODULES:
        for item in _module_items(released, module, "new") + _module_items(released, module, "improved"):
            lines.append(_bullet(item, _chunk(module)))
    lines += ["", "## Prohibited claims", "",
              "- Do not describe items under Not yet released as available.",
              "- Do not state pricing, uptime, or competitor comparisons. No verified facts are available for them.",
              ""]
    return "positioning-messaging-house", "01-positioning-messaging-house.md", "\n".join(lines), sections


def _pmm_buyers_guide(released, pending):
    sections = ("Audience and use cases", "Evaluation checklist", "Known issues to review", "Next step")
    lines = ["# Northwind App 26.12: buyers guide", "", "Version: 1.0", f"Last updated: {UPDATED}", "",
             "## Audience and use cases", ""]
    for module in MODULES:
        audiences = sorted({i["audience"] for i in _module_items(released, module) if i["audience"]})
        lines.append(f"- {module}: {'; '.join(audiences)}. [{_chunk(module)}]")
    lines += ["", "## Evaluation checklist", ""]
    for module in MODULES:
        for item in _module_items(released, module):
            if item["action"] != "None":
                lines.append(f"- Confirm your team can: {item['action']} ({module}). [{_chunk(module)}]")
    lines += ["", "## Known issues to review", ""]
    for module in MODULES:
        for item in _module_items(released, module, "known"):
            lines.append(_bullet(item, _chunk(module), prefix="Known issue: "))
    lines += ["", "## Next step", "",
              "Buyer trial, contact, and purchase path: [MISSING INFO - NEED HUMAN]", ""]
    return "buyers-guide", "02-buyers-guide.md", "\n".join(lines), sections


def _pmm_datasheet(released, pending):
    sections = ("Overview", "Features", "Requirements", "Limits", "Pricing and ordering")
    lines = ["# Datasheet: Northwind App 26.12", "", "Version: 1.0", f"Last updated: {UPDATED}", "",
             "## Overview", "",
             "Northwind App 26.12 includes released changes across five modules. "
             + " ".join(f"[{_chunk(m)}]" for m in MODULES), "",
             "## Features", ""]
    for module in MODULES:
        for item in _module_items(released, module, "new"):
            lines.append(_bullet(item, _chunk(module)))
    lines += ["", "## Requirements", ""]
    for module in MODULES:
        for item in _module_items(released, module):
            if item["action"] != "None":
                lines.append(f"- {item['action']} ({module}). [{_chunk(module)}]")
    lines += ["", "## Limits", ""]
    for module in MODULES:
        for item in _module_items(released, module, "known") + _module_items(released, module, "breaking"):
            prefix = "Known issue: " if SECTION_KEY[item["section"]] == "known" else "Breaking change: "
            lines.append(_bullet(item, _chunk(module), prefix=prefix))
    lines += ["", "## Pricing and ordering", "",
              "Pricing, packaging, and ordering: [MISSING INFO - NEED HUMAN]", ""]
    return "sales-datasheet", "03-sales-datasheet.md", "\n".join(lines), sections


def _pmm_battlecard(released, pending):
    sections = ("Positioning summary", "Our proof points", "Competitor comparison", "Objection handling", "Competitor facts")
    lines = ["# Competitive battlecard: Northwind App 26.12", "", "Version: 1.0", f"Last updated: {UPDATED}", "",
             "## Positioning summary", "",
             "Northwind App 26.12 covers staff administration, retail, finance, customer support, and supply chain. "
             + " ".join(f"[{_chunk(m)}]" for m in MODULES), "",
             "## Our proof points", ""]
    for module in MODULES:
        for item in _module_items(released, module, "new")[:2]:
            lines.append(_bullet(item, _chunk(module)))
    lines += ["", "## Competitor comparison", "",
              "Competitor names, capabilities, and pricing: [MISSING INFO - NEED HUMAN]", "",
              "## Objection handling", ""]
    for module in MODULES:
        for item in _module_items(released, module, "known"):
            lines.append(f"- Objection: {item['text']}. Response: state the known issue and the release note action. "
                         f"[{_chunk(module)}]")
    lines += ["", "## Competitor facts", "",
              "Competitor sources and verified facts: [MISSING INFO - NEED HUMAN]", ""]
    return "competitive-battlecard", "04-competitive-battlecard.md", "\n".join(lines), sections


def _pmm_launch_brief(released, pending):
    sections = ("Summary", "What is changing", "Actions required", "Known issues", "Not yet released", "Enablement and readiness")
    lines = ["# Northwind App 26.12: launch brief", "", "Version: 1.0", f"Last updated: {UPDATED}", "",
             "## Summary", "",
             "Northwind App 26.12 released changes for five modules. This brief lists what changes, required actions, "
             "and known issues. " + " ".join(f"[{_chunk(m)}]" for m in MODULES), "",
             "## What is changing", ""]
    for module in MODULES:
        new = len(_module_items(released, module, "new")) + len(_module_items(released, module, "improved"))
        fixed = len(_module_items(released, module, "fixed"))
        lines.append(f"- {module}: {new} new or improved items and {fixed} fixed items. [{_chunk(module)}]")
    lines += ["", "## Actions required", ""]
    for module in MODULES:
        for item in _module_items(released, module):
            if item["action"] != "None":
                lines.append(f"- {item['action']} ({module}). [{_chunk(module)}]")
    lines += ["", "## Known issues", ""]
    for module in MODULES:
        for item in _module_items(released, module, "known"):
            lines.append(_bullet(item, _chunk(module), prefix="Known issue: "))
    lines += ["", "## Not yet released", "",
              "Do not publish these items until they are released. Source: product team review and draft files.", ""]
    for item in pending:
        lines.append(f"- {item['text']} ({item['module']}, {item['status']}, {item['source']}). Not for publication.")
    lines += ["", "## Enablement and readiness", "",
              "- Launch date, approvers, and channels: [MISSING INFO - NEED HUMAN]",
              "- Sales and support enablement materials: [MISSING INFO - NEED HUMAN]", ""]
    return "launch-brief", "05-launch-brief.md", "\n".join(lines), sections


def build_pmm(released: list[dict], pending: list[dict]) -> dict:
    PMM_OUT.mkdir(parents=True, exist_ok=True)
    documents = {}
    for builder in (_pmm_positioning, _pmm_buyers_guide, _pmm_datasheet, _pmm_battlecard, _pmm_launch_brief):
        doc_type, filename, text, sections = builder(released, pending)
        path = PMM_OUT / filename
        if path.exists():
            text = additive_update(path.read_text(encoding="utf-8"), text)
        review = pmm_review(text, sections, FACTS)
        path.write_text(text, encoding="utf-8")
        documents[filename] = {
            "doc_type": doc_type,
            "score": review["score"],
            "readiness": review["readiness"],
            "status": review["status"],
            "named_gaps": review["named_gaps"],
        }
    report = {"documents": documents, "pending_items": len(pending)}
    (PMM_OUT / "review-report.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    return report


def build() -> dict:
    items = load_items()
    released = released_items(items)
    pending = pending_items(items)
    if not released:
        raise RuntimeError("No released release-notes items found (expected consolidcomplete.html)")
    facts_changed = sync_product_facts(released)
    kb = build_kb(released)
    pmm = build_pmm(released, pending)
    summary = {
        "items_parsed": len(items),
        "released": len(released),
        "pending_not_released": len(pending),
        "product_facts_changed": facts_changed,
        "kb": kb["after"],
        "pmm": {name: d["status"] for name, d in pmm["documents"].items()},
    }
    print(f"Release notes: {summary['released']} released items, {summary['pending_not_released']} "
          f"not-yet-released items. product-facts changed: {facts_changed}.")
    for name, status in summary["pmm"].items():
        print(f"  PMM {name}: {status}")
    print(f"  KB consolidcomplete: {kb['status']}, DITA {'PASS' if kb['after']['dita_well_formed'] else 'FAIL'}")
    sync_sample_inventory()
    propagate_to_draftbase()
    return summary


if __name__ == "__main__":
    build()

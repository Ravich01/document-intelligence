"""Deterministic validator MCP server (FastMCP). Reads the repo's real knowledge-base files.

- Terms: 01-samples/knowledge-base/terminology.csv (columns: old,new,kind)
- KB chunks: 01-samples/knowledge-base/product-facts.md, delimited by <!-- KB-NN --> markers

Run: python mcp-server/validator.py  (stdio transport)
"""
import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from mcp.server.fastmcp import FastMCP  # noqa: E402
from validate_core import (  # noqa: E402
    KB_PATH,
    REPO,
    KB_DIR,
    TERM_SOURCES,
    load_term_rows,
    split_kb_chunks,
)

mcp = FastMCP("northwind-doc-validator")

HIGH_RISK_PATTERNS = [
    r"\$\d[\d,]*",                                   # currency: $10,000, $50
    r"\b\d+\s?(?:MB|GB|KB|seconds?)\b",              # sizes and times: 5 MB, 2 seconds
    r"\b\d+%",                                       # percentages: 2%
    r"\b(?:iOS|Android)\s+\d+\+?",                   # platform versions: iOS 16+
    r"\b(?:ESC-\d+|413|v8\.4)\b",                    # error/template/version codes
    r"\b(?:Support_Agent|Supply_Planner|Store_Manager|Finance_Controller)\b",
]


def _resolve_repo_path(file_path: str) -> Path:
    """Resolve a relative (to repo root) or absolute path."""
    p = Path(file_path)
    return p if p.is_absolute() else (REPO / p).resolve()


def _load_kb_chunks(kb_path: Path | None = None) -> dict[str, dict[str, str]]:
    """Load numbered chunks from comment markers or [KB-NN] section headings."""
    source = kb_path or KB_PATH
    if not source.exists():
        return {}
    text = source.read_text(encoding="utf-8")
    marker_chunks = split_kb_chunks(text)
    if marker_chunks:
        raw = {
            f"KB-{number:02d}": content
            for number, content in marker_chunks.items()
        }
    else:
        raw = {}
        markers = list(re.finditer(r"^##\s+\[(KB-\d+)\].*$", text, flags=re.MULTILINE))
        for index, marker in enumerate(markers):
            chunk_id = marker.group(1)
            end = markers[index + 1].start() if index + 1 < len(markers) else len(text)
            if chunk_id in raw:
                raise ValueError(f"duplicate chunk marker {chunk_id}")
            raw[chunk_id] = text[marker.end():end].strip()
    return {chunk_id: {"id": chunk_id, "content": body.strip()} for chunk_id, body in raw.items()}


def _word_pattern(term: str) -> str:
    escaped = re.escape(term)
    left_boundary = r"\b" if term[:1].isalnum() else r"(?<!\w)"
    right_boundary = r"\b" if term[-1:].isalnum() else r"(?!\w)"
    return rf"{left_boundary}{escaped}{right_boundary}"


def _run_terminology_scan(text: str) -> list[dict]:
    """Flag retired terms (kind=term) and banned words (kind=banned) per line."""
    text = re.sub(r"<!--.*?-->", "", text, flags=re.DOTALL)
    if not any(p.exists() for p in TERM_SOURCES):
        return [{"error": f"No terms file found in {KB_DIR}"}]
    rules = load_term_rows()

    violations = []
    for line_num, line in enumerate(text.splitlines(), start=1):
        for rule in rules:
            if re.search(_word_pattern(rule["old"]), line, flags=re.IGNORECASE):
                violations.append({
                    "line": line_num,
                    "found": rule["old"],
                    "replacement": rule["new"],
                    "category": rule["category"],
                    "note": rule["note"],
                })
    return violations


def _run_claim_verification(text: str, kb_path: Path | None = None) -> dict:
    """Check [KB-NN] citations and high-risk facts against the cited chunks."""
    text = re.sub(r"<!--.*?-->", "", text, flags=re.DOTALL)
    chunks = _load_kb_chunks(kb_path)
    cited_ids = sorted(set(re.findall(r"\[(KB-\d+)\]", text)))
    missing_kb_ids = [cid for cid in cited_ids if cid not in chunks]
    cited_corpus = "\n".join(chunks[cid]["content"] for cid in cited_ids if cid in chunks)

    extracted: list[str] = []
    for pat in HIGH_RISK_PATTERNS:
        extracted.extend(re.findall(pat, text))
    unique_tokens = sorted(set(extracted))
    unverified = [t for t in unique_tokens if t.lower() not in cited_corpus.lower()]

    return {
        "cited_chunks": cited_ids,
        "invalid_chunk_ids": missing_kb_ids,
        "checked_facts": unique_tokens,
        "unverified_facts": unverified,
        "pass": bool(cited_ids) and not missing_kb_ids and not unverified,
    }


MISSING_MARKER = "[MISSING INFO - NEED HUMAN]"


def pmm_review(text: str, sections: tuple[str, ...], kb_path: Path | None = None) -> dict:
    """Deterministic pre-review for a PMM deliverable: structure, terms, placeholders, claims, gaps.

    Status is PENDING_HUMAN_APPROVAL only when every check passes. Any open gap
    keeps the document at NEEDS_HUMAN_EDIT and the gap lines are named in the result.
    """
    text = re.sub(r"<!--.*?-->", "", text, flags=re.DOTALL)
    lines = text.splitlines()
    checks: list[dict] = []

    def add(name: str, ok: bool, **extra) -> None:
        checks.append({"check": name, "pass": bool(ok), **extra})

    first = next((line for line in lines if line.strip()), "")
    add("title_present", first.startswith("# "))
    add("version_or_date_present", re.search(r"(Version:|Last updated:|\b\d{4}-\d{2}-\d{2}\b)", text, re.I) is not None)

    headings = {m.group(1).strip() for m in re.finditer(r"^##\s+(.+?)\s*$", text, re.M)}
    missing = [s for s in sections if s not in headings]
    add("required_sections", not missing, missing=missing)

    terms = _run_terminology_scan(text)
    add("terminology_clean", not terms, violations=terms)

    placeholders = sorted(set(re.findall(r"\[TODO[^\]]*\]|\bTBD\b", text)))
    add("no_placeholders", not placeholders, found=placeholders)

    claims = _run_claim_verification(text, kb_path)
    add(
        "claims_traceable",
        claims["pass"],
        cited_chunks=claims["cited_chunks"],
        invalid_chunk_ids=claims["invalid_chunk_ids"],
        unverified_facts=claims["unverified_facts"],
    )

    gaps = [line.strip() for line in lines if MISSING_MARKER in line]
    add("no_open_gaps", not gaps, gap_count=len(gaps))

    passed = sum(c["pass"] for c in checks)
    total = len(checks)
    score = round(100 * passed / total)
    readiness = (
        "Ready" if passed == total
        else "Needs Minor Fix" if score >= 70
        else "Needs Major Rewrite"
    )
    return {
        "score": score,
        "readiness": readiness,
        "status": "PENDING_HUMAN_APPROVAL" if passed == total else "NEEDS_HUMAN_EDIT",
        "checks": checks,
        "named_gaps": gaps,
    }


@mcp.tool()
def search_product_facts(query: str, top_k: int = 3, facts_path: str = "") -> str:
    """Retrieve matching ground-truth chunks from a local facts file."""
    facts_path = _resolve_repo_path(facts_path) if facts_path else KB_PATH
    chunks = _load_kb_chunks(facts_path)
    if not chunks:
        return json.dumps({"error": f"Knowledge base not found or has no chunks at {facts_path}"})

    query_tokens = set(re.findall(r"[a-z0-9_]+", query.lower()))
    scored = []
    for data in chunks.values():
        chunk_tokens = set(re.findall(r"[a-z0-9_]+", data["content"].lower()))
        overlap = len(query_tokens & chunk_tokens)
        if overlap > 0:
            scored.append((overlap, data))

    scored.sort(key=lambda item: item[0], reverse=True)
    results = [item[1] for item in scored[:top_k]]
    return json.dumps({"query": query, "matches": results}, indent=2)


@mcp.tool()
def check_terminology(draft_path: str) -> str:
    """Check a Markdown draft against terminology.csv for retired terms and banned words."""
    target = _resolve_repo_path(draft_path)
    if not target.exists():
        return json.dumps({"error": f"File not found: {target}"})

    violations = _run_terminology_scan(target.read_text(encoding="utf-8"))
    return json.dumps({
        "file": str(target.relative_to(REPO)),
        "pass": len(violations) == 0,
        "violation_count": len(violations),
        "violations": violations,
    }, indent=2)


@mcp.tool()
def verify_claims(draft_path: str, facts_path: str = "") -> str:
    """Verify that [KB-NN] citations and high-risk facts in a draft match product-facts.md."""
    target = _resolve_repo_path(draft_path)
    if not target.exists():
        return json.dumps({"error": f"File not found: {target}"})

    kb_path = _resolve_repo_path(facts_path) if facts_path else KB_PATH
    result = _run_claim_verification(target.read_text(encoding="utf-8"), kb_path)
    result["file"] = str(target.relative_to(REPO))
    return json.dumps(result, indent=2)


@mcp.tool()
def validate_draft(draft_path: str, dita_path: str = "", facts_path: str = "") -> str:
    """Run full deterministic pre-review (structure, terminology, claims, optional DITA XML)."""
    target = _resolve_repo_path(draft_path)
    if not target.exists():
        return json.dumps({"error": f"Draft not found: {target}"})

    text = re.sub(r"<!--.*?-->", "", target.read_text(encoding="utf-8"), flags=re.DOTALL)
    lines = text.splitlines()

    # 1. Structure
    has_h1 = any(line.startswith("# ") for line in lines)
    has_numbered_steps = any(re.match(r"^\s*1\.\s+", line) for line in lines)
    has_todo = "[TODO]" in text or "[MISSING INFO" in text

    long_paragraphs = 0
    prose_streak = 0
    for line in lines:
        stripped = line.strip()
        if not stripped or stripped.startswith(("#", "-", "*", "1.", "2.", "3.", "4.", "5.", "```", "|", ">")):
            if prose_streak > 4:
                long_paragraphs += 1
            prose_streak = 0
        else:
            prose_streak += 1
    if prose_streak > 4:
        long_paragraphs += 1

    # 2. Terminology and claims
    term_violations = _run_terminology_scan(text)
    kb_path = _resolve_repo_path(facts_path) if facts_path else KB_PATH
    claim_check = _run_claim_verification(text, kb_path)

    # 3. Optional DITA well-formedness
    dita_status = {"checked": False, "pass": True, "error": None}
    if dita_path:
        dita_file = _resolve_repo_path(dita_path)
        dita_status["checked"] = True
        if not dita_file.exists():
            dita_status["pass"] = False
            dita_status["error"] = f"DITA file not found: {dita_path}"
        else:
            try:
                ET.fromstring(dita_file.read_text(encoding="utf-8"))
            except ET.ParseError as exc:
                dita_status["pass"] = False
                dita_status["error"] = str(exc)

    # 4. Deterministic score, starts at 100
    score = 100
    if not has_h1:
        score -= 10
    if not has_numbered_steps:
        score -= 10
    if has_todo:
        score -= 15
    score -= min(15, long_paragraphs * 5)
    score -= min(30, len(term_violations) * 5)
    if not claim_check["cited_chunks"]:
        score -= 15
    score -= min(20, len(claim_check["unverified_facts"]) * 10)
    if dita_status["checked"] and not dita_status["pass"]:
        score -= 20
    score = max(0, score)

    readiness = (
        "Ready" if score >= 90 and not has_todo and not term_violations
        else "Needs Minor Fix" if score >= 70
        else "Needs Major Rewrite"
    )

    return json.dumps({
        "file": str(target.relative_to(REPO)),
        "score": score,
        "readiness": readiness,
        "checks": {
            "has_h1_title": has_h1,
            "has_numbered_steps": has_numbered_steps,
            "no_unresolved_placeholders": not has_todo,
            "long_paragraphs_over_4_lines": long_paragraphs,
            "terminology_pass": not term_violations,
            "terminology_violations": term_violations,
            "claims_traceable": claim_check["pass"],
            "claim_details": claim_check,
            "dita_xml": dita_status,
        },
    }, indent=2)


if __name__ == "__main__":
    mcp.run()

"""Deterministic validation core. The MCP server and the pipeline both call these functions.

Scores come from rules, not model output. Each check is pass/fail and equally weighted.
"""
import csv
import json
import re
import xml.etree.ElementTree as ET
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
KB_DIR = REPO / "01-samples" / "knowledge-base"
TERM_SOURCES = (KB_DIR / "terms.csv", KB_DIR / "terminology.csv")
TERMS_PATH = TERM_SOURCES[0]
STORE_PATH = REPO / "rag" / "vector-store.json"

REQUIRED_SECTIONS = ["Overview", "Prerequisites", "Steps", "Example", "Troubleshooting"]
CITATION_RE = re.compile(r"\[C:([\w\-]+#\d+)\]")
STEP_RE = re.compile(r"^\s*\d+\.\s+\S")
BULLET_RE = re.compile(r"^\s*[-*]\s")
PLACEHOLDER_RE = re.compile(r"\[(?:TODO|TBD)[^\]]*\]|\bTODO\b|\bTBD\b", re.I)
DATE_RE = re.compile(r"(Version:|Last updated:|\b\d{4}-\d{2}-\d{2}\b)", re.I)
IMG_NO_ALT_RE = re.compile(r"!\[\s*\]\(")
MISSING_MARKER = "[MISSING INFO - NEED HUMAN]"


def _word_in(term, text):
    left_boundary = r"\b" if term[:1].isalnum() else r"(?<!\w)"
    right_boundary = r"\b" if term[-1:].isalnum() else r"(?!\w)"
    return re.search(
        rf"{left_boundary}{re.escape(term)}{right_boundary}",
        text,
        re.I,
    ) is not None


def _has_section(text, name):
    return re.search(rf"^##\s+{re.escape(name)}\b", text, re.M | re.I) is not None


def _steps_body(text):
    m = re.search(r"^##\s+Steps\b.*?$(.*?)(?=^##\s|\Z)", text, re.M | re.S | re.I)
    return m.group(1) if m else ""


def _term_rows(path=None):
    """Rows from every term file (or one file when path is given)."""
    for source in ([Path(path)] if path else [p for p in TERM_SOURCES if p.exists()]):
        with open(source, newline="", encoding="utf-8") as f:
            yield from csv.DictReader(f)


def load_terms(path=None):
    terms, banned = [], []
    for row in _term_rows(path):
        old = (row.get("old") or row.get("deprecated_term") or "").strip()
        new = (row.get("new") or row.get("approved_term") or "").strip()
        kind = (row.get("kind") or ("banned" if new == "[REMOVE]" else "term")).strip()
        if kind == "banned":
            banned.append(old)
        else:
            terms.append((old, new))
    return terms, banned


def load_term_rows(path=None):
    """All rows with their category and rule_note, for reporting."""
    rules = []
    for row in _term_rows(path):
        old = (row.get("old") or row.get("deprecated_term") or "").strip()
        new = (row.get("new") or row.get("approved_term") or "").strip()
        kind = (row.get("kind") or ("banned" if new == "[REMOVE]" else "term")).strip()
        rules.append({
            "old": old,
            "new": new,
            "kind": kind,
            "category": (row.get("category") or "").strip(),
            "note": (row.get("rule_note") or "").strip(),
        })
    return rules


def load_chunk_ids(store_path=STORE_PATH):
    if not Path(store_path).exists():
        return None
    data = json.loads(Path(store_path).read_text(encoding="utf-8"))
    return {c["id"] for c in data["chunks"]}


TODO_LINE_RE = re.compile(r"\[TODO:.*\]")


def find_stale_todos(text, source_text):
    """Return TODO notes in the draft that do not appear verbatim in the source input.

    A draft can keep an old TODO after the source has been corrected (the additive
    refresh keeps existing lines). Any TODO the source no longer states is stale.
    """
    stale = []
    for line in text.splitlines():
        for m in TODO_LINE_RE.finditer(line):
            note = m.group(0)
            if note not in source_text:
                stale.append(note)
    return stale


def validate_draft_text(text, name="draft", chunk_ids=None, terms=None, banned=None, source_text=None):
    if terms is None or banned is None:
        terms, banned = load_terms()
    checks = []

    def add(check, ok, **extra):
        checks.append({"check": check, "pass": bool(ok), **extra})

    first = next((l for l in text.splitlines() if l.strip()), "")
    add("title_present", first.startswith("# "))

    missing = [s for s in REQUIRED_SECTIONS if not _has_section(text, s)]
    add("required_sections", not missing, missing=missing)

    lines = [l for l in _steps_body(text).splitlines() if l.strip()]
    numbered = [l for l in lines if STEP_RE.match(l)]
    bullets = [l for l in lines if BULLET_RE.match(l)]
    add("steps_numbered", bool(numbered) and not bullets, bullet_lines=len(bullets))

    found_banned = [b for b in banned if _word_in(b, text)]
    add("no_banned_terms", not found_banned, found=found_banned)

    found_old = [old for old, _ in terms if _word_in(old, text)]
    add("no_old_terms", not found_old, found=found_old)

    placeholders = sorted({m.group(0) for m in PLACEHOLDER_RE.finditer(text)})
    add("no_placeholders", not placeholders, found=placeholders)

    gaps = text.count(MISSING_MARKER)
    add("no_open_gaps", gaps == 0, gap_markers=gaps)

    if source_text is None:
        add("no_stale_todos", True, detail="skipped: no source text given")
    else:
        stale = find_stale_todos(text, source_text)
        add("no_stale_todos", not stale, stale_todos=stale)

    add("version_or_date_present", DATE_RE.search(text) is not None)
    add("images_have_alt_text", IMG_NO_ALT_RE.search(text) is None)

    uncited = [l.strip() for l in numbered if not CITATION_RE.search(l) and MISSING_MARKER not in l]
    add("every_step_cited", not uncited, uncited_steps=uncited)
    traceability = f"{len(numbered) - len(uncited)}/{len(numbered)} steps cited"

    if chunk_ids is None:
        add("citations_resolve", True, detail="skipped: no vector store built")
    else:
        cited = set(CITATION_RE.findall(text))
        unresolved = sorted(c for c in cited if c not in chunk_ids)
        add("citations_resolve", not unresolved, unresolved=unresolved)

    passed = sum(c["pass"] for c in checks)
    total = len(checks)
    score = round(100 * passed / total)
    if passed == total:
        readiness = "Ready"
    elif score >= 70:
        readiness = "Needs Minor Fix"
    else:
        readiness = "Needs Major Rewrite"
    return {
        "draft": name,
        "score": score,
        "readiness": readiness,
        "traceability": traceability,
        "checks": checks,
    }


def validate_draft_file(path, source_path=None):
    path = Path(path)
    terms, banned = load_terms()
    source_text = Path(source_path).read_text(encoding="utf-8") if source_path else None
    return validate_draft_text(
        path.read_text(encoding="utf-8"),
        name=path.name,
        chunk_ids=load_chunk_ids(),
        terms=terms,
        banned=banned,
        source_text=source_text,
    )


def validate_dita_text(xml_text):
    checks = []
    root, err = None, None
    try:
        root = ET.fromstring(xml_text)
    except ET.ParseError as e:
        err = str(e)
    checks.append({"check": "dita_well_formed", "pass": root is not None, "detail": err})
    if root is not None:
        checks.append({"check": "root_is_topic", "pass": root.tag == "topic"})
        checks.append({"check": "has_title", "pass": root.find("title") is not None})
        checks.append({
            "check": "no_markdown_leftovers",
            "pass": not re.search(r"^#{1,6}\s|```", xml_text, re.M),
        })
    passed = sum(c["pass"] for c in checks)
    return {
        "score": round(100 * passed / len(checks)),
        "pass": passed == len(checks),
        "checks": checks,
    }


def validate_dita_file(path):
    return validate_dita_text(Path(path).read_text(encoding="utf-8"))


def check_terminology_text(text, terms=None, banned=None):
    if terms is None or banned is None:
        terms, banned = load_terms()
    text = re.sub(r"<!--.*?-->", "", text, flags=re.DOTALL)
    return {
        "old_terms_found": [o for o, _ in terms if _word_in(o, text)],
        "banned_found": [b for b in banned if _word_in(b, text)],
    }


def check_terminology_file(path):
    return check_terminology_text(Path(path).read_text(encoding="utf-8"))


# --- Traceability: verify_claims -------------------------------------------
# Each line of a draft that states a number, role ID, or template code must
# carry a [KB-NN] citation, and every such token must appear in the cited chunk.
# Chunks in product-facts.md are delimited by <!-- KB-NN --> markers.

KB_PATH = REPO / "01-samples" / "knowledge-base" / "product-facts.md"
KB_CITATION_RE = re.compile(r"\[KB-(\d+)\]")
KB_MARKER_RE = re.compile(r"^<!--[ \t]*KB-(\d+)[ \t]*-->[ \t]*$", re.M)
RAG_CITATION_RE = re.compile(r"\[C:[^\]]*\]")
STEP_PREFIX_RE = re.compile(r"^\s*\d+\.\s+")
ISO_DATE_RE = re.compile(r"\b\d{4}-\d{2}-\d{2}\b")
ROLE_ID_RE = re.compile(r"\b[A-Z][a-z]+(?:_[A-Z][a-z]+)+\b")
TEMPLATE_CODE_RE = re.compile(r"\b[A-Z]{2,}-\d+\b")
NUMBER_RE = re.compile(r"(?<![\w.])\$?\d+(?:[,.]\d+)*%?(?![\w-])")


def _token_in(token, text):
    return re.search(rf"(?<![\w.]){re.escape(token)}(?![\w-])", text) is not None


def split_kb_chunks(kb_text):
    """Map chunk number -> chunk text, using <!-- KB-NN --> markers."""
    matches = list(KB_MARKER_RE.finditer(kb_text))
    chunks = {}
    for i, m in enumerate(matches):
        num = int(m.group(1))
        if num in chunks:
            raise ValueError(f"duplicate chunk marker KB-{num:02d}")
        end = matches[i + 1].start() if i + 1 < len(matches) else len(kb_text)
        chunks[num] = kb_text[m.end():end]
    return chunks


def extract_claims(line):
    """Return the checkable tokens on one line: role IDs, template codes, numbers."""
    s = KB_CITATION_RE.sub(" ", line)
    s = RAG_CITATION_RE.sub(" ", s)
    s = STEP_PREFIX_RE.sub("", s)
    s = ISO_DATE_RE.sub(" ", s)
    roles = ROLE_ID_RE.findall(s)
    codes = TEMPLATE_CODE_RE.findall(s)
    s = TEMPLATE_CODE_RE.sub(" ", ROLE_ID_RE.sub(" ", s))
    return roles + codes + NUMBER_RE.findall(s)


def verify_claims_text(text, kb_text=None):
    if kb_text is None:
        kb_text = KB_PATH.read_text(encoding="utf-8")
    chunks = split_kb_chunks(kb_text)
    findings, checked = [], 0
    for lineno, line in enumerate(text.splitlines(), 1):
        claims = extract_claims(line)
        if not claims:
            continue
        checked += len(claims)
        cited = [int(n) for n in KB_CITATION_RE.findall(line)]
        if not cited:
            findings.append({"line": lineno, "problem": "no_kb_citation", "claims": claims})
            continue
        unknown = [f"KB-{n:02d}" for n in cited if n not in chunks]
        if unknown:
            findings.append({"line": lineno, "problem": "unresolved_citation", "citations": unknown})
            continue
        source = "\n".join(chunks[n] for n in cited)
        missing = [c for c in claims if not _token_in(c, source)]
        if missing:
            findings.append({
                "line": lineno,
                "problem": "claim_not_in_cited_chunk",
                "missing": missing,
                "citations": [f"KB-{n:02d}" for n in cited],
            })
    return {
        "pass": not findings,
        "claims_checked": checked,
        "findings": findings,
    }


def verify_claims_file(draft_path, kb_path=None):
    kb_path = Path(kb_path) if kb_path else KB_PATH
    return verify_claims_text(
        Path(draft_path).read_text(encoding="utf-8"),
        kb_text=kb_path.read_text(encoding="utf-8"),
    )

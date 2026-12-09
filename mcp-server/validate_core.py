"""Deterministic validation core. The MCP server and the pipeline both call these functions.

Scores come from rules, not model output. Each check is pass/fail and equally weighted.
"""
import csv
import json
import re
import xml.etree.ElementTree as ET
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
TERMS_PATH = REPO / "samples" / "knowledge-base" / "terminology.csv"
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
    return re.search(rf"\b{re.escape(term)}\b", text, re.I) is not None


def _has_section(text, name):
    return re.search(rf"^##\s+{re.escape(name)}\b", text, re.M | re.I) is not None


def _steps_body(text):
    m = re.search(r"^##\s+Steps\b.*?$(.*?)(?=^##\s|\Z)", text, re.M | re.S | re.I)
    return m.group(1) if m else ""


def load_terms(path=TERMS_PATH):
    terms, banned = [], []
    with open(path, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            kind = (row.get("kind") or "term").strip()
            if kind == "banned":
                banned.append(row["old"].strip())
            else:
                terms.append((row["old"].strip(), (row.get("new") or "").strip()))
    return terms, banned


def load_chunk_ids(store_path=STORE_PATH):
    if not Path(store_path).exists():
        return None
    data = json.loads(Path(store_path).read_text(encoding="utf-8"))
    return {c["id"] for c in data["chunks"]}


def validate_draft_text(text, name="draft", chunk_ids=None, terms=None, banned=None):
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


def validate_draft_file(path):
    path = Path(path)
    terms, banned = load_terms()
    return validate_draft_text(
        path.read_text(encoding="utf-8"),
        name=path.name,
        chunk_ids=load_chunk_ids(),
        terms=terms,
        banned=banned,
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
    return {
        "old_terms_found": [o for o, _ in terms if _word_in(o, text)],
        "banned_found": [b for b in banned if _word_in(b, text)],
    }


def check_terminology_file(path):
    return check_terminology_text(Path(path).read_text(encoding="utf-8"))

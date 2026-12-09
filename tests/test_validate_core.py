"""Offline tests. No API key needed: python -m pytest tests -q"""
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "mcp-server"))

from validate_core import (  # noqa: E402
    KB_PATH,
    extract_claims,
    load_terms,
    split_kb_chunks,
    validate_dita_text,
    validate_draft_text,
    verify_claims_text,
)

KB = """<!-- KB-01 -->
## Sign in
Five failed sign-in attempts lock the account for 15 minutes.
<!-- KB-02 -->
## Export
CSV exports support up to 10,000 rows. The fee is $50. Coverage is 2%.
Finance_Controller can export. Code ESC-99 applies.
"""

GOOD = """# Sign in to the Northwind App

Version: 3.2
Last updated: 2026-11-01

## Overview
Sign in with your work email.

## Prerequisites
You need a work email address and password.

## Steps
1. Open the sign-in page in your browser. [C:product-facts#2]
2. Enter your work email and password. [C:product-facts#2]
3. Select Sign in. [C:product-facts#2]

## Example
Enter your work email and password, then select Sign in.

## Troubleshooting
If you are locked out, wait 15 minutes. [C:product-facts#2]
"""

BAD = """# login guide

## Steps
- click login
- [TODO] add lockout info
1. Our seamless login experience. [MISSING INFO - NEED HUMAN]
"""


def test_good_draft_is_ready():
    terms, banned = load_terms()
    report = validate_draft_text(GOOD, chunk_ids={"product-facts#2"}, terms=terms, banned=banned)
    assert report["readiness"] == "Ready", report
    assert report["score"] == 100
    assert report["traceability"] == "3/3 steps cited"


def test_bad_draft_fails_terminology_placeholders_and_gaps():
    terms, banned = load_terms()
    report = validate_draft_text(BAD, chunk_ids={"product-facts#2"}, terms=terms, banned=banned)
    failing = {c["check"] for c in report["checks"] if not c["pass"]}
    assert "no_old_terms" in failing
    assert "no_banned_terms" in failing
    assert "no_placeholders" in failing
    assert "no_open_gaps" in failing
    assert report["readiness"] != "Ready"


def test_unknown_citation_is_flagged():
    terms, banned = load_terms()
    text = GOOD.replace("product-facts#2", "product-facts#99")
    report = validate_draft_text(text, chunk_ids={"product-facts#2"}, terms=terms, banned=banned)
    failing = {c["check"] for c in report["checks"] if not c["pass"]}
    assert "citations_resolve" in failing


def test_dita_well_formed_and_malformed():
    ok = validate_dita_text('<topic id="sign-in"><title>Sign in</title><body><p>Hi</p></body></topic>')
    assert ok["pass"]
    bad = validate_dita_text("<topic><title>Sign in</topic>")
    assert not bad["pass"]


def test_claims_pass_when_cited_chunk_contains_them():
    draft = "1. Wait 15 minutes after five failed attempts. [KB-01]\n"
    report = verify_claims_text(draft, kb_text=KB)
    assert report["pass"], report
    assert report["claims_checked"] == 1


def test_claim_cited_to_wrong_chunk_fails():
    report = verify_claims_text("Exports reach 10,000 rows. [KB-01]\n", kb_text=KB)
    assert not report["pass"]
    assert report["findings"][0]["problem"] == "claim_not_in_cited_chunk"
    assert report["findings"][0]["missing"] == ["10,000"]


def test_uncited_claim_fails():
    report = verify_claims_text("Accounts lock for 15 minutes.\n", kb_text=KB)
    assert report["findings"][0]["problem"] == "no_kb_citation"


def test_unknown_chunk_id_fails():
    report = verify_claims_text("Accounts lock for 15 minutes. [KB-09]\n", kb_text=KB)
    assert report["findings"][0]["problem"] == "unresolved_citation"


def test_role_ids_and_template_codes_are_checked():
    ok = verify_claims_text("Finance_Controller can export. [KB-02]\n", kb_text=KB)
    assert ok["pass"], ok
    bad = verify_claims_text("Use template ESC-99. [KB-01]\n", kb_text=KB)
    assert bad["findings"][0]["missing"] == ["ESC-99"]


def test_currency_and_percent_tokens():
    assert verify_claims_text("The fee is $50. [KB-02]\n", kb_text=KB)["pass"]
    assert verify_claims_text("Coverage is 2%. [KB-02]\n", kb_text=KB)["pass"]
    assert not verify_claims_text("Coverage is 20%. [KB-02]\n", kb_text=KB)["pass"]


def test_step_numbers_dates_and_rag_citations_are_not_claims():
    line = "3. Select Sign in on 2026-11-01. [C:product-facts#2]"
    assert extract_claims(line) == []
    assert verify_claims_text(line + "\n", kb_text=KB)["pass"]


def test_real_knowledge_base_has_baseline_and_release_chunks():
    chunks = split_kb_chunks(KB_PATH.read_text(encoding="utf-8"))
    assert sorted(chunks) == list(range(1, 12))
    assert "15 minutes" in chunks[1]
    assert "40% faster" in chunks[7]
    assert "under 3 seconds" in chunks[11]

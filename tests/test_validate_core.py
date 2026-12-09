"""Offline tests. No API key needed: python -m pytest tests -q"""
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "mcp-server"))

from validate_core import load_terms, validate_dita_text, validate_draft_text  # noqa: E402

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

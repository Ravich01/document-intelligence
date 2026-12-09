import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "mcp-server"))
sys.path.insert(0, str(REPO / "src"))

import validator  # noqa: E402
from pmm_transform import GAP, PMM_TYPES, to_pmm  # noqa: E402

KB_TOPIC = """# Reset a forgotten password in the Northwind App

Version: 1.0
Last updated: 2026-12-09

## Overview

Reset your password from the sign-in page if you forget it.

## Prerequisites

- Access to your work email address. [KB-02]

## Steps

1. Open the Northwind App sign-in page in your browser. [KB-01]
2. Select Forgot password. [KB-02]
3. Open the reset link within 30 minutes. [KB-02]

## Example

Select Forgot password and open the reset link within 30 minutes. [KB-02]

## Troubleshooting

If five failed sign-in attempts lock your account, wait 15 minutes before you try again. [KB-01]
"""

FACTS = REPO / "01-samples" / "knowledge-base" / "product-facts.md"


def test_every_pmm_type_has_its_sections_and_a_gap():
    for doc_type, spec in PMM_TYPES.items():
        doc = to_pmm(KB_TOPIC, doc_type, "2026-12-09")
        for section in spec["sections"]:
            assert f"## {section}" in doc
        assert GAP in doc


def test_pmm_review_passes_structure_and_names_the_gap():
    doc = to_pmm(KB_TOPIC, "launch-brief", "2026-12-09")
    result = validator.pmm_review(doc, PMM_TYPES["launch-brief"]["sections"], FACTS)

    failing = [c["check"] for c in result["checks"] if not c["pass"]]
    assert failing == ["no_open_gaps"]
    assert result["status"] == "NEEDS_HUMAN_EDIT"
    assert len(result["named_gaps"]) == 1


def test_pmm_review_flags_a_missing_section_and_unverified_number():
    text = "# Launch brief: Test\n\nVersion: 1.0\n\n## Summary\n\nUploads are limited to 9 MB. [KB-01]\n"
    result = validator.pmm_review(text, PMM_TYPES["launch-brief"]["sections"], FACTS)

    by_name = {c["check"]: c for c in result["checks"]}
    assert not by_name["required_sections"]["pass"]
    assert not by_name["claims_traceable"]["pass"]
    assert result["status"] == "NEEDS_HUMAN_EDIT"

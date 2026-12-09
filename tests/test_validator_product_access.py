import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "mcp-server"))

import validator  # noqa: E402
from validate_core import load_terms, load_term_rows  # noqa: E402

PRODUCT_ACCESS = REPO / "samples" / "knowledge-base" / "product-access.md"


def test_pmm_terms_schema_loads_replacements_and_banned_words():
    terms, banned = load_terms()
    rules = load_term_rows()

    assert ("AcmeCloud", "Northwind App") in terms
    assert "blazing-fast" in banned
    assert any(rule["old"] == "click on" for rule in rules)


def test_product_access_rag_retrieves_retail_facts():
    result = json.loads(validator.search_product_facts(
        "Retail POS Sync barcode inventory 2 seconds iOS 16 Android 13",
        top_k=3,
        facts_path=str(PRODUCT_ACCESS),
    ))

    assert result["matches"]
    assert result["matches"][0]["id"] == "KB-04"
    assert "2 seconds" in result["matches"][0]["content"]


def test_product_access_claim_verification_checks_selected_chunk():
    draft = (
        "Barcode scans update online inventory within 2 seconds. [KB-04]\n"
        "Supported devices include iOS 16 and Android 13 tablets. [KB-04]\n"
    )

    result = validator._run_claim_verification(draft, PRODUCT_ACCESS)

    assert result["pass"]
    assert result["cited_chunks"] == ["KB-04"]


def test_canonical_kb_search_retrieves_release_note_facts():
    result = json.loads(validator.search_product_facts(
        "lot traceability batch genealogy under 3 seconds",
        top_k=3,
    ))

    assert any(
        match["id"] == "KB-11" and "under 3 seconds" in match["content"]
        for match in result["matches"]
    )

import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "mcp-server"))
sys.path.insert(0, str(REPO / "src"))

import validator  # noqa: E402
from validate_core import check_terminology_text, load_terms, load_term_rows  # noqa: E402
from transforms import rebrand  # noqa: E402

PRODUCT_ACCESS = REPO / "01-samples" / "knowledge-base" / "product-access.md"


def test_pmm_terms_schema_loads_replacements_and_banned_words():
    terms, banned = load_terms()
    rules = load_term_rows()

    assert ("AcmeCloud", "Northwind App") in terms
    assert "blazing-fast" in banned
    assert any(rule["old"] == "click on" for rule in rules)


def test_seeded_deprecated_terms_and_hype_are_flagged():
    text = (
        "AcmeCloud and AcmeCloud Supply Chain offer a revolutionary, seamless, "
        "blazing-fast, cutting-edge, effortless workflow."
    )

    result = check_terminology_text(text)

    assert "AcmeCloud" in result["old_terms_found"]
    assert "AcmeCloud Supply Chain" in result["old_terms_found"]
    assert set(result["banned_found"]) == {
        "revolutionary",
        "seamless",
        "blazing-fast",
        "cutting-edge",
        "effortless",
    }


def test_rebrand_handles_specific_brand_names_and_ui_language():
    terms, _ = load_terms()
    text = (
        "AcmeCloud Supply Chain login: click on Submit and utilize the option. "
        "[TODO] screenshot."
    )

    branded = rebrand(text, terms)
    remaining = check_terminology_text(branded)
    flagged = check_terminology_text(text)

    assert branded == (
        "Northwind Supply Chain sign in: select Submit and use the option. "
        "[MISSING INFO - NEED HUMAN] screenshot."
    )
    assert {
        "AcmeCloud",
        "AcmeCloud Supply Chain",
        "login",
        "click on",
        "utilize",
        "[TODO]",
    }.issubset(set(flagged["old_terms_found"]))
    assert remaining["old_terms_found"] == []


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

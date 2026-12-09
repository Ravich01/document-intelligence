import sys
import xml.etree.ElementTree as ET
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "mcp-server"))
sys.path.insert(0, str(REPO / "src"))

import release_notes  # noqa: E402
from dita import md_to_dita  # noqa: E402
from validate_core import validate_dita_text  # noqa: E402


def test_md_to_dita_builds_topic_with_nested_sections_and_lists():
    md = (
        "# Demo topic\n\nVersion: 1.0\n\n## Steps\n\n1. Open the page. [KB-01]\n2. Select Sign in.\n\n"
        "### Known issues\n\n- Dark mode may lag. (All users). Action: None. [KB-07]\n"
    )
    xml_text = md_to_dita(md)
    root = ET.fromstring(xml_text)
    assert root.tag == "topic"
    assert root.find("title").text == "Demo topic"
    assert len(root.findall(".//ol/li")) == 2
    assert len(root.findall(".//ul/li")) == 1
    assert "<!-- KB-01 -->" not in xml_text  # citations stripped unless keep_citations=True
    assert validate_dita_text(xml_text)["pass"]
    assert "<!-- KB-01 -->" in md_to_dita(md, keep_citations=True)
    assert "retired sentence" not in md_to_dita("# Demo\n\n<!-- retired sentence -->\n\nActive text.")
    assert "<!-- approved=true -->" in md_to_dita("# Demo\n\n<!-- approved=true -->")


def test_parse_item_splits_text_audience_action_and_ids():
    item = release_notes.parse_item(
        "Automated staff onboarding provisions SSO accounts (IT administrators). Action: Connect HRIS. ( KAN-87 )"
    )
    assert item == {
        "text": "Automated staff onboarding provisions SSO accounts",
        "audience": "IT administrators",
        "action": "Connect HRIS",
        "ids": ["KAN-87"],
    }


def test_released_items_are_the_only_ones_that_feed_facts():
    items = release_notes.load_items()
    released = release_notes.released_items(items)
    assert released and all(i["status"] == "Released" for i in released)
    assert all(i["status"] != "Released" for i in release_notes.pending_items(items))


def test_product_fact_chunk_update_adds_without_removing_existing_facts():
    current = (
        "# Product facts\n\n"
        "<!-- KB-07 -->\n## Admin Staff Module 26.12\n- Existing fact.\n\n"
        "<!-- KB-08 -->\n## Retail Module 26.12\n- Existing retail fact.\n"
    )
    generated = (
        "<!-- KB-07 -->\n## Admin Staff Module 26.12\n- Existing fact.\n- New fact.\n\n"
        "<!-- KB-08 -->\n## Retail Module 26.12\n- New retail fact.\n"
    )

    updated = release_notes._merge_fact_chunks(current, generated, "<!-- KB-07 -->")

    assert "- Existing fact." in updated
    assert "- New fact." in updated
    assert "- Existing retail fact." in updated
    assert "- New retail fact." in updated

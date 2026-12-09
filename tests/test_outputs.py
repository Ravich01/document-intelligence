import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "src"))

from outputs import additive_update  # noqa: E402


def test_additive_update_keeps_old_text_and_adds_new_text_without_duplicates():
    current = "# Topic\n\n## Details\n\n- Keep this entry.\n"
    generated = "# Topic\n\n## Details\n\n- Keep this entry.\n- Add this entry.\n"

    updated = additive_update(current, generated)

    assert "- Keep this entry." in updated
    assert "- Add this entry." in updated
    assert updated.count("- Keep this entry.") == 1
    assert additive_update(updated, generated) == updated


def test_additive_update_respects_writer_commented_content():
    current = "# Topic\n\n## Details\n\n<!--\n- Retire this entry.\n-->\n"
    generated = "# Topic\n\n## Details\n\n- Retire this entry.\n- Add this entry.\n"

    updated = additive_update(current, generated)

    assert "<!--\n- Retire this entry.\n-->" in updated
    assert "- Add this entry." in updated
    assert updated.count("Retire this entry.") == 1


def test_approval_is_kept_for_unchanged_content_and_cleared_when_new_content_is_added():
    current = "# Topic\n\n## Details\n\n- Existing entry.\n\n<!-- approved=true -->\n"

    unchanged = additive_update(current, "# Topic\n\n## Details\n\n- Existing entry.\n")
    updated = additive_update(
        current,
        "# Topic\n\n## Details\n\n- Existing entry.\n- New entry.\n",
    )

    assert "<!-- approved=true -->" in unchanged
    assert "<!-- approved=true -->" not in updated
    assert "- Existing entry." in updated
    assert "- New entry." in updated

"""Offline tests for the stale-TODO guardrail. python -m pytest tests -q"""
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "mcp-server"))

from validate_core import find_stale_todos, validate_draft_text  # noqa: E402

SOURCE = "- [TODO: Current note about KB-10.]\n"


def test_todo_in_source_is_not_stale():
    draft = "# T\n\n- [TODO: Current note about KB-10.]\n"
    assert find_stale_todos(draft, SOURCE) == []


def test_todo_removed_from_source_is_stale():
    draft = "# T\n\n- [TODO: Old note about KB-02.]\n"
    assert find_stale_todos(draft, SOURCE) == ["[TODO: Old note about KB-02.]"]


def test_validator_fails_on_stale_todo_and_skips_without_source():
    draft = "# Title\n\n## Steps\n\n1. Do it. [C:product-facts#2]\n\n- [TODO: Old note about KB-02.]\n"
    result = validate_draft_text(draft, source_text=SOURCE, terms=[], banned=[])
    check = next(c for c in result["checks"] if c["check"] == "no_stale_todos")
    assert check["pass"] is False
    assert check["stale_todos"] == ["[TODO: Old note about KB-02.]"]
    skipped = validate_draft_text(draft, terms=[], banned=[])
    check = next(c for c in skipped["checks"] if c["check"] == "no_stale_todos")
    assert check["pass"] is True

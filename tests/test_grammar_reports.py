import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "src"))

import grammar_reports  # noqa: E402


def test_findings_propagate_between_scopes_without_duplicates(tmp_path, monkeypatch):
    monkeypatch.setattr(grammar_reports, "REPO", tmp_path)
    samples = tmp_path / "samples"
    samples.mkdir()
    (samples / grammar_reports.REPORT_NAME).write_text(
        json.dumps({
            "version": 1,
            "scope": "samples",
            "status": "reviewed",
            "files_reviewed": ["samples/input.md"],
            "entries": [{
                "file": "samples/input.md",
                "line": 2,
                "type": "spelling",
                "incorrect": "recieve",
                "suggested": "receive",
                "context": "Please recieve it.",
            }],
            "needs_human_review": [],
        }),
        encoding="utf-8",
    )
    (tmp_path / "draftbase").mkdir()
    (tmp_path / "initialdeliverables").mkdir()

    grammar_reports.propagate_to_draftbase()
    grammar_reports.propagate_to_draftbase()
    grammar_reports.propagate_to_initialdeliverables()

    draftbase_report = json.loads(
        (tmp_path / "draftbase" / grammar_reports.REPORT_NAME).read_text(encoding="utf-8")
    )
    initial_report = json.loads(
        (tmp_path / "initialdeliverables" / grammar_reports.REPORT_NAME).read_text(encoding="utf-8")
    )
    assert len(draftbase_report["inherited_entries"]) == 1
    assert draftbase_report["inherited_entries"][0]["origin_scope"] == "samples"
    assert len(initial_report["inherited_entries"]) == 1
    assert initial_report["inherited_entries"][0]["incorrect"] == "recieve"
    assert initial_report["inherited_entries"][0]["available_in"] == "initialdeliverables"

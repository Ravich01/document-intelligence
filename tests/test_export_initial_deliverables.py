import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "src"))

import export_initial_deliverables as exporter  # noqa: E402


def test_exporter_routes_approved_module_pmm_to_module_folder(tmp_path, monkeypatch):
    repo = tmp_path
    draftbase = repo / "02-draftbase"
    samples = repo / "01-samples"
    out = repo / "03-initialdeliverables"
    source_dir = draftbase / "PMM" / "modules" / "finance" / "buyers-guide"
    drafts_dir = source_dir / "drafts"
    drafts_dir.mkdir(parents=True)
    (source_dir / "draft-final.md").write_text(
        "# Buyer's guide\n\n<!-- approved=true -->\n",
        encoding="utf-8",
    )
    (drafts_dir / "review-report.json").write_text(
        json.dumps({"module": "finance", "doc_type": "buyers-guide"}),
        encoding="utf-8",
    )

    def fake_write_formats(source, destination, title):
        destination.mkdir(parents=True, exist_ok=True)
        html_path = destination / f"{title}.html"
        html_path.write_text("html", encoding="utf-8")
        return html_path

    monkeypatch.setattr(exporter, "REPO", repo)
    monkeypatch.setattr(exporter, "DRAFTBASE", draftbase)
    monkeypatch.setattr(exporter, "SAMPLES", samples)
    monkeypatch.setattr(exporter, "OUT", out)
    monkeypatch.setattr(exporter, "write_formats", fake_write_formats)
    monkeypatch.setattr(exporter, "propagate_to_initialdeliverables", lambda: None)

    exporter.main()

    destination = out / "PMM" / "05-initial-finance"
    assert (destination / "buyers-guide-finance.html").is_file()
    assert not (destination / "buyers-guide-finance.pdf").exists()
    registry = json.loads((draftbase / "initialdeliverables-entry.json").read_text(encoding="utf-8"))
    assert registry["entries"][0]["module"] == "05-initial-finance"

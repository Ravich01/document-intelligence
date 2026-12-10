"""Offline tests for the guardrail monitor. python -m pytest tests -q"""
import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "mcp-server"))

from guardrail_monitor import (  # noqa: E402
    append_log,
    check_draft,
    kb_sources,
    rag_freshness,
    run_monitor,
)

KB = """<!-- KB-01 -->
## Sign in
Five failed sign-in attempts lock the account for 15 minutes.
<!-- KB-02 -->
## Export
CSV exports support up to 10,000 rows. Coverage is 2%.
"""


def _kb_dir(tmp_path, text=KB):
    d = tmp_path / "kb"
    d.mkdir()
    (d / "product-facts.md").write_text(text, encoding="utf-8")
    return d


def _store(tmp_path, kb_dir, with_sources=True):
    store = {"n_chunks": 0, "avg_len": 0, "df": {}, "chunks": []}
    if with_sources:
        store["sources"] = kb_sources(kb_dir)
    p = tmp_path / "vector-store.json"
    p.write_text(json.dumps(store), encoding="utf-8")
    return p


def _draft(tmp_path, body):
    p = tmp_path / "draft.md"
    p.write_text(body, encoding="utf-8")
    return p


def test_rag_fresh_when_index_matches_kb(tmp_path):
    kb_dir = _kb_dir(tmp_path)
    store = _store(tmp_path, kb_dir)
    assert rag_freshness(store, kb_dir)["status"] == "pass"


def test_rag_fails_when_kb_changed_after_index_built(tmp_path):
    kb_dir = _kb_dir(tmp_path)
    store = _store(tmp_path, kb_dir)
    (kb_dir / "product-facts.md").write_text(KB + "New limit: 65%.\n", encoding="utf-8")
    result = rag_freshness(store, kb_dir)
    assert result["status"] == "fail"
    assert result["changed_sources"] == ["product-facts.md"]


def test_rag_warns_when_index_has_no_fingerprints(tmp_path):
    kb_dir = _kb_dir(tmp_path)
    store = _store(tmp_path, kb_dir, with_sources=False)
    assert rag_freshness(store, kb_dir)["status"] == "warn"


def test_rag_fails_when_index_missing(tmp_path):
    kb_dir = _kb_dir(tmp_path)
    assert rag_freshness(tmp_path / "nope.json", kb_dir)["status"] == "fail"


def test_clean_draft_passes(tmp_path):
    draft = _draft(tmp_path, "Lockout lasts 15 minutes. [KB-01]\n")
    result = check_draft(draft, KB)
    assert result["status"] == "pass"
    assert result["findings"] == []


def test_metric_absent_from_kb_is_ahead_of_kb(tmp_path):
    # The scenario: positioning doc states 65% before product-facts.md has it.
    draft = _draft(tmp_path, "Teams cut sign-in support tickets by 65%. [KB-01]\n")
    result = check_draft(draft, KB)
    assert result["status"] == "fail"
    (finding,) = result["findings"]
    assert finding["problem"] == "ahead_of_kb"
    assert finding["orphan_claims"] == ["65%"]
    assert "product-facts.md" in finding["hint"]


def test_fact_in_wrong_chunk_is_not_ahead_of_kb(tmp_path):
    # 10,000 exists in the KB, just not in the chunk the draft cites.
    draft = _draft(tmp_path, "Exports support 10,000 rows. [KB-01]\n")
    (finding,) = check_draft(draft, KB)["findings"]
    assert finding["problem"] == "claim_not_in_cited_chunk"
    assert "orphan_claims" not in finding


def test_run_monitor_overall_fail_and_log(tmp_path):
    kb_dir = _kb_dir(tmp_path)
    kb_path = kb_dir / "product-facts.md"
    store = _store(tmp_path, kb_dir)
    draft = _draft(tmp_path, "Adoption is 65%. [KB-01]\n")

    report = run_monitor([str(draft)], store_path=store, kb_path=kb_path, kb_dir=kb_dir)
    assert report["overall"] == "fail"
    assert [c["check"] for c in report["checks"]] == ["rag_freshness", "draft_claims"]

    log = tmp_path / "events.jsonl"
    append_log(report, log)
    append_log(report, log)
    lines = log.read_text(encoding="utf-8").splitlines()
    assert len(lines) == 2
    assert json.loads(lines[0])["overall"] == "fail"


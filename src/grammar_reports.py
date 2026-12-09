"""Track reviewed inputs and carry spelling/grammar findings through output stages."""

import json
from pathlib import Path


REPO = Path(__file__).resolve().parent.parent
REPORT_NAME = "grammar-spelling-report.json"
TEXT_SUFFIXES = {".html", ".md", ".txt"}


def _report_path(scope: str) -> Path:
    return REPO / scope / REPORT_NAME


def _load(scope: str) -> dict:
    path = _report_path(scope)
    if path.exists():
        return json.loads(path.read_text(encoding="utf-8"))
    return {
        "version": 1,
        "scope": scope,
        "status": "pending_review",
        "files_reviewed": [],
        "entries": [],
        "needs_human_review": [],
    }


def _write(scope: str, report: dict) -> None:
    path = _report_path(scope)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")


def sync_sample_inventory() -> dict:
    """Record newly available prose inputs for the grammar reviewer."""
    report = _load("01-samples")
    current_files = sorted(
        path.relative_to(REPO).as_posix()
        for path in (REPO / "01-samples").rglob("*")
        if path.is_file()
        and path.suffix.lower() in TEXT_SUFFIXES
        and path.name != REPORT_NAME
    )
    reviewed = set(report.get("files_reviewed", []))
    report["inputs_seen"] = current_files
    report["pending_review"] = [path for path in current_files if path not in reviewed]
    if report["pending_review"]:
        report["status"] = "pending_review"
    elif report.get("status") == "pending_review":
        report["status"] = "reviewed"
    _write("01-samples", report)
    return report


def _entry_key(entry: dict) -> tuple:
    return (
        entry.get("origin_scope", entry.get("scope", "")),
        entry.get("origin_file", entry.get("file", "")),
        entry.get("line", 0),
        entry.get("type", ""),
        entry.get("incorrect", ""),
        entry.get("suggested", ""),
        entry.get("context", ""),
    )


def _carry_entries(upstream_scope: str, downstream_scope: str) -> dict:
    upstream = _load(upstream_scope)
    downstream = _load(downstream_scope)
    inherited = downstream.setdefault("inherited_entries", [])
    known = {_entry_key(entry) for entry in inherited}

    incoming = list(upstream.get("inherited_entries", []))
    incoming.extend(upstream.get("entries", []))
    for entry in incoming:
        carried = dict(entry)
        carried.setdefault("origin_scope", upstream_scope)
        carried.setdefault("origin_file", entry.get("file", ""))
        carried["available_in"] = downstream_scope
        key = _entry_key(carried)
        if key not in known:
            inherited.append(carried)
            known.add(key)

    sources = downstream.setdefault("upstream_reports", [])
    upstream_path = f"{upstream_scope}/{REPORT_NAME}"
    if upstream_path not in sources:
        sources.append(upstream_path)
    if inherited or downstream.get("entries") or downstream.get("needs_human_review"):
        downstream["status"] = "reviewed_with_findings"
    elif upstream.get("status") == "pending_review":
        downstream["status"] = "pending_upstream_review"
    _write(downstream_scope, downstream)
    return downstream


def propagate_entries(upstream_scope: str, downstream_scope: str) -> dict:
    """Public additive propagation used by each pipeline stage."""
    return _carry_entries(upstream_scope, downstream_scope)


def propagate_to_draftbase() -> dict:
    return _carry_entries("01-samples", "02-draftbase")


def propagate_to_initialdeliverables() -> dict:
    sample_report = _load("01-samples")
    draftbase_report = _load("02-draftbase")
    # Carry the full lineage even when draftbase has not yet been refreshed.
    target = _load("03-initialdeliverables")
    inherited = target.setdefault("inherited_entries", [])
    known = {_entry_key(item) for item in inherited}
    for entry in [*sample_report.get("inherited_entries", []), *sample_report.get("entries", [])]:
        entry.setdefault("origin_scope", "01-samples")
        entry.setdefault("origin_file", entry.get("file", ""))
        entry["available_in"] = "03-initialdeliverables"
        if _entry_key(entry) not in known:
            inherited.append(entry)
            known.add(_entry_key(entry))
    _write("03-initialdeliverables", target)
    return _carry_entries("02-draftbase", "03-initialdeliverables")

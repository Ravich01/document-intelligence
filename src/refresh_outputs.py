#!/usr/bin/env python3
"""Update outputs under 02-draftbase/ whenever anything under 01-samples/ changes.

Safe to run often: it fingerprints 01-samples/ and does nothing when the fingerprint is unchanged.
  python src/refresh_outputs.py          rebuild only when 01-samples/ changed
  python src/refresh_outputs.py --force  rebuild regardless

Generated Markdown is updated additively: existing content is retained and new
entries are appended. To suppress an old entry, wrap it in an HTML comment.

Builds both: the release-notes module (01-samples/release-notes -> KB topic, PMM suite, product facts)
and the demo inputs in src/run_demo.py (every input with a section set). Inputs without a section set
need the live pipeline (src/run_live.py, needs ANTHROPIC_API_KEY).

A Claude Code PostToolUse hook in .claude/settings.json runs this after file edits.
"""
import hashlib
import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
STATE = REPO / "02-draftbase" / ".refresh-state.json"
sys.path.insert(0, str(REPO / "src"))

from grammar_reports import propagate_to_draftbase, sync_sample_inventory  # noqa: E402


def fingerprint() -> str:
    digest = hashlib.sha256()
    for path in sorted((REPO / "01-samples").rglob("*")):
        if path.is_file() and path.name not in {"draftbase-entry.json", "grammar-spelling-report.json"}:
            digest.update(path.relative_to(REPO).as_posix().encode("utf-8"))
            digest.update(path.read_bytes())
    return digest.hexdigest()


def main() -> None:
    sync_sample_inventory()
    propagate_to_draftbase()
    current = fingerprint()
    previous = json.loads(STATE.read_text(encoding="utf-8")).get("fingerprint") if STATE.exists() else None
    if previous == current and "--force" not in sys.argv:
        import module_pmm

        count = module_pmm.generate_module_pmm()
        print(f"Generated or updated {count} module-level PMM drafts.")
        print("02-draftbase/ is up to date with 01-samples/.")
        return

    import release_notes
    import run_demo
    import module_pmm

    release_notes.build()
    run_demo.run(REPO / "02-draftbase" / "KB", REPO / "expected-outputs", REPO / "02-draftbase" / "PMM")
    count = module_pmm.generate_module_pmm()
    print(f"Generated or updated {count} module-level PMM drafts.")
    propagate_to_draftbase()
    STATE.parent.mkdir(parents=True, exist_ok=True)
    STATE.write_text(json.dumps({"fingerprint": current}, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()

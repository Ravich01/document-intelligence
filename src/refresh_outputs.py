#!/usr/bin/env python3
"""Regenerate KB and PMM outputs whenever anything under samples/ changes.

Safe to run often: it fingerprints samples/ and does nothing when the fingerprint is unchanged.
Run manually with `python src/refresh_outputs.py`, or use `--force` to rebuild regardless.
A Claude Code PostToolUse hook in .claude/settings.json runs it after file edits.
"""
import hashlib
import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
STATE = REPO / "outputs" / ".refresh-state.json"
sys.path.insert(0, str(REPO / "src"))


def fingerprint() -> str:
    digest = hashlib.sha256()
    for path in sorted((REPO / "samples").rglob("*")):
        if path.is_file():
            digest.update(path.relative_to(REPO).as_posix().encode("utf-8"))
            digest.update(path.read_bytes())
    return digest.hexdigest()


def main() -> None:
    current = fingerprint()
    previous = json.loads(STATE.read_text(encoding="utf-8")).get("fingerprint") if STATE.exists() else None
    if previous == current and "--force" not in sys.argv:
        print("Outputs are up to date with samples/.")
        return

    import run_demo

    run_demo.run(REPO / "outputs" / "KB", REPO / "expected-outputs", REPO / "outputs" / "PMM")
    STATE.parent.mkdir(parents=True, exist_ok=True)
    STATE.write_text(json.dumps({"fingerprint": current}, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()

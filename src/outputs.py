"""Shared output helpers: keep superseded versions before a new version replaces them."""
import shutil
import time
from pathlib import Path


def archive_previous(out_dir: Path, new_final: str, final_name: str = "draft-final.md") -> bool:
    """If the final file would change, move the current finals and drafts into drafts/previous/<stamp>/.

    Returns True when something was archived. Unchanged output leaves no archive.
    """
    current = out_dir / final_name
    if not current.exists() or current.read_text(encoding="utf-8") == new_final:
        return False
    dest = out_dir / "drafts" / "previous" / time.strftime("%Y%m%d-%H%M%S")
    dest.mkdir(parents=True, exist_ok=True)
    stem = Path(final_name).stem
    candidates = [current, *out_dir.glob(f"{stem}.*"), *(out_dir / "drafts").glob("*.*")]
    for path in candidates:
        if path.is_file():
            shutil.move(str(path), dest / path.name)
    return True


def snapshot(src: Path, dst: Path) -> None:
    """Mirror a finished output folder (current versions only) into the reference snapshot."""
    if dst.exists():
        shutil.rmtree(dst)
    shutil.copytree(src, dst, ignore=shutil.ignore_patterns("previous"))

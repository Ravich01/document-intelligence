"""Shared layout rules for 01-samples/feed-* inputs and 02-draftbase/ output folders.

Inputs live in 01-samples/feed-<module>/ (feed-pmm-scripts/ keeps the PMM scripts).
Outputs live in 02-draftbase/KB/draft-kb-<module>/draft-<name>/ and
02-draftbase/PMM/draft-PMM-<module>/draft-<name>/.

Scripts ask this module where things are instead of hard-coding folder names.
"""

from pathlib import Path


REPO = Path(__file__).resolve().parent.parent
SAMPLES = REPO / "01-samples"
DRAFTBASE = REPO / "02-draftbase"

INPUT_EXTENSIONS = {".txt", ".md", ".html"}
DRAFT_PREFIX = "draft-"

# Keyword rules, checked in order. Anything unmatched belongs to general.
_MODULE_KEYWORDS = (
    ("customer", "customer-support"),
    ("support", "customer-support"),
    ("finance", "finance"),
    ("supply", "supply-chain"),
    ("retail", "retail"),
    ("admin", "admin"),
)


def module_for_name(name: str) -> str:
    lowered = name.lower()
    for keyword, module in _MODULE_KEYWORDS:
        if keyword in lowered:
            return module
    return "general"


def input_name(folder_name: str) -> str:
    """Return the input name for a draft folder: 'draft-consolidcomplete' -> 'consolidcomplete'."""
    if folder_name.startswith(DRAFT_PREFIX):
        return folder_name[len(DRAFT_PREFIX):]
    return folder_name


def module_of_draft_dir(path: Path) -> str | None:
    """Read the module from a draft-kb-<module> or draft-PMM-<module> parent folder, if there is one."""
    parent = path.parent.name
    for prefix in ("draft-kb-", "draft-PMM-"):
        if parent.startswith(prefix):
            return parent[len(prefix):]
    return None


def find_input(stem: str) -> Path | None:
    """Find a sample input by file stem, wherever it sits under 01-samples/feed-*/."""
    matches = sorted(
        path
        for path in SAMPLES.rglob("*")
        if path.is_file()
        and path.stem == stem
        and path.suffix.lower() in INPUT_EXTENSIONS
        and any(part.startswith("feed-") for part in path.relative_to(SAMPLES).parts[:-1])
    )
    return matches[0] if matches else None


def feed_inputs() -> list[tuple[str, Path]]:
    """Every input under 01-samples/feed-*/ as (module, path), sorted by path."""
    found = []
    for path in sorted(SAMPLES.rglob("*")):
        if not path.is_file() or path.suffix.lower() not in INPUT_EXTENSIONS:
            continue
        if not any(part.startswith("feed-") for part in path.relative_to(SAMPLES).parts[:-1]):
            continue
        found.append((module_for_name(path.stem), path))
    return found


def kb_draft_dir(base: Path, name: str, module: str | None = None) -> Path:
    """Where a KB draft for `name` belongs: <base>/draft-kb-<module>/draft-<name>."""
    module = module or module_for_name(name)
    return base / f"draft-kb-{module}" / f"{DRAFT_PREFIX}{name}"


def pmm_draft_dir(base: Path, name: str, module: str | None = None) -> Path:
    """Where a PMM draft for `name` belongs: <base>/draft-PMM-<module>/draft-<name>."""
    module = module or module_for_name(name)
    return base / f"draft-PMM-{module}" / f"{DRAFT_PREFIX}{name}"


def find_draft_dir(root: Path, name: str) -> Path | None:
    """Find an existing draft folder for `name` under root, nested or legacy flat."""
    if not root.is_dir():
        return None
    targets = {f"{DRAFT_PREFIX}{name}", name}
    for path in sorted(root.rglob("*")):
        if path.is_dir() and path.name in targets and "previous" not in path.relative_to(root).parts:
            if (path / "drafts").is_dir() or (path / "draft-final.md").is_file():
                return path
    return None

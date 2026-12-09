"""Shared output helpers for preserving and updating generated documents."""
import copy
import re
import shutil
import time
from pathlib import Path


HEADING = re.compile(r"^(#{1,6})\s+.+$")
HTML_COMMENT = re.compile(r"<!--(.*?)-->", re.DOTALL)
APPROVAL_MARKER = re.compile(r"<!--\s*approved\s*=\s*true\s*-->", re.IGNORECASE)


def _normalise_line(line: str) -> str:
    line = re.sub(r"^[-*+]\s+|^\d+[.)]\s+", "", line.strip())
    return " ".join(line.split()).casefold()


def _parse_markdown(text: str) -> dict:
    root = {"heading": None, "level": 0, "lines": [], "children": []}
    stack = [root]
    fenced = False
    for line in text.splitlines():
        if line.strip().startswith(("```", "~~~")):
            fenced = not fenced
        heading = None if fenced else HEADING.match(line)
        if heading:
            level = len(heading.group(1))
            while stack[-1]["level"] >= level:
                stack.pop()
            node = {
                "heading": line,
                "level": level,
                "lines": [],
                "children": [],
            }
            stack[-1]["children"].append(node)
            stack.append(node)
        else:
            stack[-1]["lines"].append(line)
    return root


def _merge_nodes(existing: dict, incoming: dict, commented: set[str]) -> bool:
    changed = False
    old_lines = existing["lines"]
    old_nonempty = {_normalise_line(line) for line in old_lines if line.strip()}
    new_lines = []
    for line in incoming["lines"]:
        normalised = _normalise_line(line)
        if not line.strip():
            continue
        if normalised in old_nonempty or normalised in commented:
            continue
        old_nonempty.add(normalised)
        new_lines.append(line)
    if new_lines:
        if old_lines and old_lines[-1].strip():
            old_lines.append("")
        old_lines.extend(new_lines)
        changed = True

    for new_child in incoming["children"]:
        match = next(
            (child for child in existing["children"] if child["heading"] == new_child["heading"]),
            None,
        )
        if match is None:
            existing["children"].append(copy.deepcopy(new_child))
            changed = True
        else:
            changed = _merge_nodes(match, new_child, commented) or changed
    return changed


def _render_markdown(node: dict) -> str:
    parts = []
    lines = node["lines"][:]
    while lines and not lines[0].strip():
        lines.pop(0)
    while lines and not lines[-1].strip():
        lines.pop()
    if node["heading"]:
        parts.append(node["heading"])
    if lines:
        parts.append("\n".join(lines))
    parts.extend(_render_markdown(child) for child in node["children"])
    return "\n\n".join(part for part in parts if part)


def additive_update(current: str, generated: str) -> str:
    """Keep existing Markdown and append new generated content; commented lines stay suppressed."""
    old_comments = [
        _normalise_line(line)
        for comment in HTML_COMMENT.findall(current)
        for line in comment.splitlines()
        if line.strip()
    ]
    old_tree = _parse_markdown(current)
    new_tree = _parse_markdown(generated)
    changed = _merge_nodes(old_tree, new_tree, set(old_comments))
    result = _render_markdown(old_tree).rstrip() + "\n"
    if changed:
        result = APPROVAL_MARKER.sub("", result)
    return result


def archive_previous(out_dir: Path, new_final: str, final_name: str = "draft-final.md") -> bool:
    """If the additive final changes, archive current finals and drafts under drafts/previous/<stamp>/.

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

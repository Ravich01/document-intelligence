"""Transform a grounded KB topic (draft-v2 Markdown) into a product marketing (PMM) deliverable.

The PMM document reuses the KB topic's cited facts, so both document types stay consistent.
Launch-date, approver, pricing, and call-to-action details are never in the facts. They are
written as [MISSING INFO - NEED HUMAN] and reported as named gaps.
"""
import re

GAP = "[MISSING INFO - NEED HUMAN]"

PMM_TYPES = {
    "launch-brief": {
        "label": "Launch brief",
        "sections": ("Summary", "Capabilities", "Limits and guardrails", "Enablement and readiness"),
    },
    "sales-one-pager": {
        "label": "Sales one-pager",
        "sections": ("Summary", "Key capabilities", "Limits", "Next step"),
    },
    "datasheet": {
        "label": "Datasheet",
        "sections": ("Overview", "Features", "Requirements", "Limits", "Pricing and ordering"),
    },
}


def _kb_sections(md):
    title = re.search(r"^#\s+(.+?)\s*$", md, re.M).group(1)
    parts = re.split(r"^##\s+(.+?)\s*$", md, flags=re.M)
    sections = {parts[i]: parts[i + 1] for i in range(1, len(parts) - 1, 2)}
    return title, sections


def _items(block):
    """Strip list markers (numbers or dashes) and return one string per non-empty line."""
    items = []
    for line in block.splitlines():
        line = line.strip()
        if line:
            items.append(re.sub(r"^(\d+\.|-)\s+", "", line))
    return items


def _bullets(items):
    return "\n".join(f"- {item}" for item in items)


def to_pmm(kb_md, doc_type, updated):
    """Build a PMM deliverable of doc_type from a KB topic's Markdown."""
    if doc_type not in PMM_TYPES:
        raise ValueError(f"Unknown PMM type: {doc_type}")
    title, s = _kb_sections(kb_md)
    overview = " ".join(_items(s["Overview"]))
    prereqs = _items(s["Prerequisites"])
    steps = _items(s["Steps"])
    limits = _items(s["Troubleshooting"])

    if doc_type == "launch-brief":
        heading = f"Launch brief: {title}"
        body = [
            ("Summary", overview),
            ("Capabilities", _bullets(steps)),
            ("Limits and guardrails", _bullets(limits)),
            ("Enablement and readiness", _bullets(prereqs + [f"Launch date, approvers, and channels: {GAP}"])),
        ]
    elif doc_type == "sales-one-pager":
        heading = title
        body = [
            ("Summary", overview),
            ("Key capabilities", _bullets(steps)),
            ("Limits", _bullets(limits)),
            ("Next step", f"Call to action and destination: {GAP}"),
        ]
    else:
        heading = f"Datasheet: {title}"
        body = [
            ("Overview", overview),
            ("Features", _bullets(steps)),
            ("Requirements", _bullets(prereqs)),
            ("Limits", _bullets(limits)),
            ("Pricing and ordering", f"Pricing, packaging, and ordering: {GAP}"),
        ]

    lines = [f"# {heading}", "", "Version: 1.0", f"Last updated: {updated}"]
    for name, content in body:
        lines += ["", f"## {name}", "", content]
    return "\n".join(lines).rstrip() + "\n"

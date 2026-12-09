"""Markdown topic to DITA topic converter. Mapping follows .claude/skills/dita-converter/SKILL.md.

| Markdown            | DITA                                              |
|---------------------|---------------------------------------------------|
| # Title             | <topic id="..."><title>...</title>                 |
| ## / ### Section    | <section><title>...</title> ... </section> (nested)|
| Prose paragraph     | <p>...</p>                                         |
| Numbered list       | <ol><li><p>...</p></li></ol>                       |
| Bullet list         | <ul><li><p>...</p></li></ul>                       |
| `code`              | <codeph>code</codeph>                              |
| **bold**            | <b>bold</b>                                        |
| [KB-NN] citation    | <!-- KB-NN --> (only when keep_citations=True)     |

Final customer-facing DITA strips citations (cleanup-and-convert skill). Pass keep_citations=True
only for the cited draft.
"""
import re
from xml.sax.saxutils import escape

CITATION = re.compile(r"\s*\[((?:KB-\d+)|(?:C:[^\]]+))\]")
APPROVAL_MARKER = re.compile(r"<!--\s*approved\s*=\s*true\s*-->", re.IGNORECASE)
LINK = re.compile(r"\[([^\]]+)\]\([^)]*\)")
CODE = re.compile(r"`([^`]+)`")
BOLD = re.compile(r"\*\*(.+?)\*\*")
HEADING = re.compile(r"^(#{1,6})\s+(.*\S)\s*$")
NUMBERED = re.compile(r"^\d+\.\s+(.*\S)\s*$")
BULLET = re.compile(r"^[-*]\s+(.*\S)\s*$")
QUOTE = re.compile(r"^>\s?(.*)$")


def _slug(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-") or "topic"


def _inline(text: str, keep_citations: bool) -> str:
    text = LINK.sub(r"\1", text)
    cites = [c for c in CITATION.findall(text)]
    text = CITATION.sub("", text).strip()
    text = escape(text)
    text = BOLD.sub(r"<b>\1</b>", text)
    text = CODE.sub(r"<codeph>\1</codeph>", text)
    if keep_citations:
        text += "".join(f" <!-- {c} -->" for c in cites)
    return text


def md_to_dita(md: str, keep_citations: bool = False) -> str:
    approved = bool(APPROVAL_MARKER.search(md))
    md = re.sub(r"<!--.*?-->", "", md, flags=re.DOTALL)
    lines = md.splitlines()
    title = next((m.group(2) for m in (HEADING.match(l) for l in lines) if m and len(m.group(1)) == 1), None)
    if title is None:
        raise ValueError("Markdown topic needs a '# Title' line")

    out = [f'<topic id="{_slug(title)}">', f"  <title>{_inline(title, False)}</title>", "  <body>"]
    depth = 0  # open <section> elements
    para: list[str] = []
    items: list[str] = []
    list_tag = None

    def close_block() -> None:
        nonlocal para, items, list_tag
        if para:
            out.append("    <p>" + _inline(" ".join(para), keep_citations) + "</p>")
            para = []
        if items:
            out.append(f"    <{list_tag}>")
            out.extend(f"      <li><p>{_inline(i, keep_citations)}</p></li>" for i in items)
            out.append(f"    </{list_tag}>")
            items, list_tag = [], None

    def indent(n: int) -> str:
        return "  " * (n + 2)

    for raw in lines:
        line = raw.rstrip()
        if not line.strip():
            close_block()
            continue
        heading = HEADING.match(line)
        if heading:
            level = len(heading.group(1))
            if level == 1:
                continue  # already emitted as <title>
            close_block()
            while depth >= level - 1 and depth > 0:
                depth -= 1
                out.append(indent(depth) + "</section>")
            out.append(indent(depth) + "<section>")
            out.append(indent(depth + 1) + f"<title>{_inline(heading.group(2), False)}</title>")
            depth += 1
            continue
        number = NUMBERED.match(line)
        bullet = BULLET.match(line)
        if number or bullet:
            if para:
                close_block()
            kind = "ol" if number else "ul"
            if list_tag and list_tag != kind:
                close_block()
            list_tag = kind
            items.append((number or bullet).group(1))
            continue
        quote = QUOTE.match(line)
        text = quote.group(1) if quote else line.strip()
        if items:
            close_block()
        para.append(text)
    close_block()

    while depth > 0:
        depth -= 1
        out.append(indent(depth) + "</section>")
    out += ["  </body>", "</topic>"]
    if approved:
        out.append("<!-- approved=true -->")
    return '<?xml version="1.0" encoding="UTF-8"?>\n' + "\n".join(out) + "\n"

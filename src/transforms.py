"""Deterministic transforms: rebrand terms and remove duplicate sentences."""
import re

PROSE_SKIP = re.compile(r"^\s*(#|\d+\.\s|[-*]\s|>|\||!\[)")
CITATION = re.compile(r"\[C:[^\]]+\]")


def _match_case(src, new):
    if src.isupper():
        return new.upper()
    if src[:1].isupper():
        return new[:1].upper() + new[1:]
    return new


def rebrand(text, terms):
    """Replace retired terms longest-first to prevent short terms masking specific names."""
    for old, new in sorted(terms, key=lambda term: len(term[0]), reverse=True):
        if not new:
            continue
        left_boundary = r"\b" if old[:1].isalnum() else r"(?<!\w)"
        right_boundary = r"\b" if old[-1:].isalnum() else r"(?!\w)"
        pattern = re.compile(rf"{left_boundary}{re.escape(old)}{right_boundary}", re.I)
        text = pattern.sub(lambda m, n=new: _match_case(m.group(0), n), text)
    return text


def dedupe_sentences(text):
    """Drop repeated prose sentences across the document. Headings, list items, tables, and images are left alone."""
    seen, out = set(), []
    for line in text.split("\n"):
        if not line.strip() or PROSE_SKIP.match(line):
            out.append(line)
            continue
        kept = []
        for sentence in re.split(r"(?<=[.!?])\s+", line):
            key = re.sub(r"\s+", " ", CITATION.sub("", sentence)).strip().lower()
            if key and key in seen:
                continue
            if key:
                seen.add(key)
            kept.append(sentence)
        out.append(" ".join(kept))
    return "\n".join(out)

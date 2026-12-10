#!/usr/bin/env python3
"""Chunk knowledge-base Markdown by heading and write a local BM25 index.

Chunk IDs have the form <file-stem>#<n> and match the [C:...] citations the Drafter writes.
Run: python rag/ingest.py
"""
import hashlib
import json
import re
import sys
from collections import Counter
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
KB_DIR = REPO / "01-samples" / "knowledge-base"
STORE = REPO / "rag" / "vector-store.json"
MAX_WORDS = 350
STOPWORDS = {
    "a", "an", "the", "and", "or", "of", "to", "in", "on", "for", "with", "at", "by",
    "from", "is", "are", "be", "it", "this", "that", "as", "up", "how", "do", "i",
    "my", "your", "you", "we", "then", "so", "if",
}


def tokenize(text):
    return [w for w in re.findall(r"[a-z0-9][a-z0-9\-]*", text.lower()) if w not in STOPWORDS]


def split_sections(md):
    """Split on H1 and H2 headings. Each section keeps its heading line."""
    sections, heading, buf = [], "Introduction", []
    for line in md.splitlines():
        if re.match(r"^#{1,2}\s", line):
            if buf:
                sections.append((heading, "\n".join(buf).strip()))
            heading, buf = line.lstrip("#").strip(), [line]
        else:
            buf.append(line)
    if buf:
        sections.append((heading, "\n".join(buf).strip()))
    return [s for s in sections if s[1]]


def split_long(text):
    """Split oversized sections on paragraph boundaries, at most MAX_WORDS per chunk."""
    if len(text.split()) <= MAX_WORDS:
        return [text]
    parts, cur, count = [], [], 0
    for para in re.split(r"\n\s*\n", text):
        n = len(para.split())
        if cur and count + n > MAX_WORDS:
            parts.append("\n\n".join(cur))
            cur, count = [], 0
        cur.append(para)
        count += n
    if cur:
        parts.append("\n\n".join(cur))
    return parts


def build():
    chunks = []
    # sha256 per source file, so the guardrail monitor can tell when the index
    # was built from KB text that has since changed.
    sources = {}
    for path in sorted(KB_DIR.glob("*.md")):
        n = 0
        raw = path.read_bytes()
        sources[path.name] = hashlib.sha256(raw).hexdigest()
        for heading, body in split_sections(raw.decode("utf-8")):
            for piece in split_long(body):
                n += 1
                tokens = tokenize(piece)
                chunks.append({
                    "id": f"{path.stem}#{n}",
                    "source": path.name,
                    "heading": heading,
                    "text": piece,
                    "tf": dict(Counter(tokens)),
                    "len": len(tokens),
                })
    df = Counter()
    for c in chunks:
        df.update(c["tf"].keys())
    avg_len = sum(c["len"] for c in chunks) / len(chunks) if chunks else 0.0
    store = {
        "n_chunks": len(chunks),
        "avg_len": avg_len,
        "df": dict(df),
        "sources": sources,
        "chunks": chunks,
    }
    STORE.parent.mkdir(parents=True, exist_ok=True)
    STORE.write_text(json.dumps(store, indent=2), encoding="utf-8")
    return store


if __name__ == "__main__":
    s = build()
    print(f"Indexed {s['n_chunks']} chunks into {STORE.relative_to(REPO)}")

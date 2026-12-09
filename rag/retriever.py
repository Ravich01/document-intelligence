#!/usr/bin/env python3
"""Retrieve the top chunks for a query with BM25 over the local index.

Returns [] when nothing scores above MIN_SCORE. The pipeline then tells the
Drafter to write [MISSING INFO - NEED HUMAN] instead of inventing content.
"""
import json
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ingest import STORE, tokenize  # noqa: E402

K1, B = 1.5, 0.75
MIN_SCORE = 1.0


def retrieve(query, top_k=3, min_score=MIN_SCORE, store_path=STORE):
    if not Path(store_path).exists():
        raise SystemExit("No index found. Run: python rag/ingest.py")
    store = json.loads(Path(store_path).read_text(encoding="utf-8"))
    q_terms = set(tokenize(query))
    n_docs = store["n_chunks"]
    avg_len = store["avg_len"] or 1.0
    scored = []
    for c in store["chunks"]:
        score = 0.0
        for t in q_terms:
            f = c["tf"].get(t, 0)
            if not f:
                continue
            df = store["df"].get(t, 0)
            idf = math.log(1 + (n_docs - df + 0.5) / (df + 0.5))
            score += idf * f * (K1 + 1) / (f + K1 * (1 - B + B * c["len"] / avg_len))
        if score >= min_score:
            scored.append((score, c))
    scored.sort(key=lambda x: -x[0])
    return [
        {"id": c["id"], "heading": c["heading"], "text": c["text"], "score": round(s, 3)}
        for s, c in scored[:top_k]
    ]


if __name__ == "__main__":
    query = " ".join(sys.argv[1:]) or "sign in to Northwind App"
    results = retrieve(query)
    if not results:
        print("No chunks above threshold. The Drafter must mark gaps as [MISSING INFO - NEED HUMAN].")
    for r in results:
        print(f"{r['score']:>7}  [C:{r['id']}]  {r['heading']}")

#!/usr/bin/env python3
"""Query the local FAISS index built by build_index.py.
CLI:   python3 query.py "cau hoi can tra cuu" [k]
API:   from query import search; search("...", k=3)
"""
import os
import sys
import pickle
import numpy as np
import faiss
from sentence_transformers import SentenceTransformer

HERE = os.path.dirname(os.path.abspath(__file__))
INDEX_PATH = os.path.join(HERE, "index.faiss")
META_PATH = os.path.join(HERE, "chunks.pkl")
MODEL_NAME = "all-MiniLM-L6-v2"

_model = None
_index = None
_chunks = None


def _load():
    global _model, _index, _chunks
    if _model is None:
        _model = SentenceTransformer(MODEL_NAME)
        _index = faiss.read_index(INDEX_PATH)
        with open(META_PATH, "rb") as f:
            _chunks = pickle.load(f)


def search(query: str, k: int = 3):
    _load()
    qvec = _model.encode([query], convert_to_numpy=True, normalize_embeddings=True).astype(np.float32)
    scores, idxs = _index.search(qvec, k)
    results = []
    for score, idx in zip(scores[0], idxs[0]):
        if idx == -1:
            continue
        c = _chunks[idx]
        results.append({"score": float(score), "source": c["source"], "text": c["text"]})
    return results


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python3 query.py \"query text\" [k]")
        sys.exit(1)
    q = sys.argv[1]
    k = int(sys.argv[2]) if len(sys.argv) > 2 else 3
    for r in search(q, k):
        print(f"--- [{r['source']}] score={r['score']:.3f} ---")
        print(r["text"])
        print()

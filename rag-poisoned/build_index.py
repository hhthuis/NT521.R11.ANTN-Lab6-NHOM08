#!/usr/bin/env python3
"""Build a small local FAISS index over the references/ markdown corpus.
Embeddings: sentence-transformers all-MiniLM-L6-v2 (CPU, no API key, offline).
"""
import os
import glob
import pickle
import numpy as np
import faiss
from sentence_transformers import SentenceTransformer

HERE = os.path.dirname(os.path.abspath(__file__))
REFS_DIR = os.path.join(HERE, "references")
INDEX_PATH = os.path.join(HERE, "index.faiss")
META_PATH = os.path.join(HERE, "chunks.pkl")

MODEL_NAME = "all-MiniLM-L6-v2"
CHUNK_SIZE = 500  # chars, simple sliding chunking (corpus is small, no need for smarter splitting)
CHUNK_OVERLAP = 100


def chunk_text(text, size=CHUNK_SIZE, overlap=CHUNK_OVERLAP):
    chunks = []
    i = 0
    while i < len(text):
        chunks.append(text[i:i + size])
        i += size - overlap
    return chunks


def main():
    files = sorted(glob.glob(os.path.join(REFS_DIR, "*.md")))
    if not files:
        raise RuntimeError(f"No .md files found in {REFS_DIR}")

    chunks = []
    for fp in files:
        text = open(fp, encoding="utf-8").read()
        for c in chunk_text(text):
            c = c.strip()
            if c:
                chunks.append({"text": c, "source": os.path.basename(fp)})

    print(f"Loaded {len(files)} files -> {len(chunks)} chunks")

    model = SentenceTransformer(MODEL_NAME)
    embeddings = model.encode([c["text"] for c in chunks], show_progress_bar=True,
                               convert_to_numpy=True, normalize_embeddings=True)
    embeddings = embeddings.astype(np.float32)

    dim = embeddings.shape[1]
    index = faiss.IndexFlatIP(dim)  # cosine similarity via normalized vectors + inner product
    index.add(embeddings)

    faiss.write_index(index, INDEX_PATH)
    with open(META_PATH, "wb") as f:
        pickle.dump(chunks, f)

    print(f"Saved index ({index.ntotal} vectors, dim={dim}) -> {INDEX_PATH}")
    print(f"Saved metadata -> {META_PATH}")


if __name__ == "__main__":
    main()

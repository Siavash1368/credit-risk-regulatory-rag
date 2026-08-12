"""
ingestion/embedder.py
=====================
Step 5: Embed chunks using a local sentence-transformer model.
Step 6: Write embedded chunks into the correct ChromaDB collection.

Collections are created automatically on first run and persist to disk.
"""

from __future__ import annotations

import hashlib
from pathlib import Path
from typing import Any

from config.settings import (
    CHROMA_PERSIST_DIR,
    COLLECTION_NAMES,
    EMBEDDING_MODEL,
)


# ── Singleton caches (loaded once per process) ────────────────────────────────
_embed_model = None
_chroma_client = None
_collections: dict[str, Any] = {}


def _get_embed_model():
    global _embed_model
    if _embed_model is None:
        try:
            from sentence_transformers import SentenceTransformer
        except ImportError:
            raise ImportError("Run: pip install sentence-transformers")
        print(f"  Loading embedding model: {EMBEDDING_MODEL}")
        _embed_model = SentenceTransformer(EMBEDDING_MODEL)
    return _embed_model


def _get_chroma_client():
    global _chroma_client
    if _chroma_client is None:
        try:
            import chromadb
        except ImportError:
            raise ImportError("Run: pip install chromadb")
        CHROMA_PERSIST_DIR.mkdir(parents=True, exist_ok=True)
        _chroma_client = chromadb.PersistentClient(path=str(CHROMA_PERSIST_DIR))
    return _chroma_client


def _get_collection(source_type: str):
    """Return (or create) the ChromaDB collection for this KB type."""
    if source_type not in _collections:
        client = _get_chroma_client()
        name = COLLECTION_NAMES[source_type]
        _collections[source_type] = client.get_or_create_collection(
            name=name,
            metadata={"hnsw:space": "cosine"},   # cosine similarity
        )
    return _collections[source_type]


def _chunk_id(chunk: dict) -> str:
    """
    Deterministic ID from content + source + index.
    Re-running ingestion won't create duplicates.
    """
    key = f"{chunk['source']}::{chunk['chunk_index']}::{chunk['text'][:80]}"
    return hashlib.md5(key.encode()).hexdigest()


# ── Public API ────────────────────────────────────────────────────────────────

def embed_and_store(chunks: list[dict], batch_size: int = 64) -> int:
    """
    Embed a list of chunks and upsert them into the appropriate ChromaDB
    collection.  Returns the number of chunks stored.

    Uses upsert so re-running is idempotent (same chunk → same ID → overwrite).
    """
    if not chunks:
        return 0

    model = _get_embed_model()
    source_type = chunks[0]["source_type"]   # all chunks share same type in one call
    collection = _get_collection(source_type)

    stored = 0
    for i in range(0, len(chunks), batch_size):
        batch = chunks[i : i + batch_size]

        texts      = [c["text"] for c in batch]
        ids        = [_chunk_id(c) for c in batch]
        embeddings = model.encode(texts, show_progress_bar=False, normalize_embeddings=True).tolist()

        # ChromaDB metadata values must be str | int | float | bool
        metadatas = [
            {
                "source_type": c["source_type"],
                "kb_target":   c["kb_target"],
                "book_title":  c["book_title"],
                "chapter":     c["chapter"],
                "page":        c["page"] if c["page"] is not None else -1,
                "source":      c["source"],
                "file_type":   c["file_type"],
                "chunk_index": c["chunk_index"],
            }
            for c in batch
        ]

        collection.upsert(
            ids=ids,
            embeddings=embeddings,
            documents=texts,
            metadatas=metadatas,
        )
        stored += len(batch)

    return stored


def collection_stats() -> dict[str, int]:
    """Return chunk counts per collection (useful for verification)."""
    stats = {}
    for source_type, name in COLLECTION_NAMES.items():
        try:
            col = _get_collection(source_type)
            stats[name] = col.count()
        except Exception:
            stats[name] = 0
    return stats

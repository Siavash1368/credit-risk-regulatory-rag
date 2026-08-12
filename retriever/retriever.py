"""
retriever/retriever.py
======================
Step 2 — given a question, find the most relevant chunks
from the right ChromaDB collection(s).

The three lines that matter:
    q_vector = model.encode(question)
    results  = collection.query(q_vector, n_results=k)
    return   results["documents"]
"""

from __future__ import annotations

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from config.settings import CHROMA_PERSIST_DIR, COLLECTION_NAMES, EMBEDDING_MODEL

# ── Singleton caches ──────────────────────────────────────────────────────────
_model      = None
_client     = None
_collections: dict[str, any] = {}


def _get_model():
    global _model
    if _model is None:
        from sentence_transformers import SentenceTransformer
        _model = SentenceTransformer(EMBEDDING_MODEL)
    return _model


def _get_collection(source_type: str):
    global _client
    if source_type not in _collections:
        import chromadb
        if _client is None:
            _client = chromadb.PersistentClient(path=str(CHROMA_PERSIST_DIR))
        name = COLLECTION_NAMES[source_type]
        _collections[source_type] = _client.get_collection(name)
    return _collections[source_type]


# ── Router — decides which KB(s) to search ────────────────────────────────────

REGULATION_KEYWORDS = [
    "regulation", "regulatory", "compliance", "ifrs", "basel", "sr 11-7",
    "sr11-7", "capital", "requirement", "governance", "audit", "validation",
    "documentation", "model risk", "supervisory", "cre", "bcbs", "mandate",
    "must", "shall", "required", "prohibited", "guideline", "policy",
]

DATA_KEYWORDS = [
    "column", "feature", "variable", "dataset", "csv", "data", "field",
    "dtype", "missing", "null", "sample", "application", "bureau",
    "previous", "installment", "pos_cash", "credit_card", "target",
    "sk_id", "ext_source", "amt_", "days_", "flag_", "cnt_",
]


def _route(question: str) -> list[str]:
    """
    Decide which KB(s) to search based on question content.
    Returns a list of source_type strings.
    """
    q_lower = question.lower()

    hits_reg  = sum(1 for kw in REGULATION_KEYWORDS if kw in q_lower)
    hits_data = sum(1 for kw in DATA_KEYWORDS       if kw in q_lower)

    # Always search methodology — it is the core KB
    sources = ["methodology"]

    # Add regulation if the question has regulatory flavour
    if hits_reg >= 1:
        sources.append("regulation")

    # Add data KB if question is about the dataset
    if hits_data >= 1:
        sources.append("data")

    # For general questions with no strong signal — search all three
    if hits_reg == 0 and hits_data == 0:
        sources = ["methodology", "regulation", "data"]

    return sources


# ── Public API ────────────────────────────────────────────────────────────────

def retrieve(
    question: str,
    n_results: int = 5,
    sources: list[str] | None = None,
) -> list[dict]:
    """
    Retrieve the most relevant chunks for a question.

    Args:
        question:  the user's question
        n_results: how many chunks to return per collection
        sources:   override auto-routing — e.g. ["regulation", "methodology"]

    Returns:
        list of chunk dicts with keys:
            text, source_type, book_title, chapter, page, score
    """
    model = _get_model()

    # Embed the question — same model as ingestion
    q_vector = model.encode(
        question,
        normalize_embeddings=True,
    ).tolist()

    # Route to the right collection(s)
    search_sources = sources or _route(question)

    chunks: list[dict] = []

    for source_type in search_sources:
        try:
            col = _get_collection(source_type)
            results = col.query(
                query_embeddings=[q_vector],
                n_results=min(n_results, col.count()),
                include=["documents", "metadatas", "distances"],
            )

            for doc, meta, dist in zip(
                results["documents"][0],
                results["metadatas"][0],
                results["distances"][0],
            ):
                chunks.append({
                    "text":        doc,
                    "source_type": source_type,
                    "book_title":  meta.get("book_title", "unknown"),
                    "chapter":     meta.get("chapter", "unknown"),
                    "page":        meta.get("page", -1),
                    "score":       round(1 - dist, 3),  # cosine similarity
                })

        except Exception as e:
            print(f"  Warning: could not search {source_type} KB: {e}")

    # Sort all chunks by score descending
    chunks.sort(key=lambda c: c["score"], reverse=True)

    return chunks


def format_context(chunks: list[dict]) -> str:
    """
    Format retrieved chunks into a clean context string for the LLM prompt.
    Each chunk is labelled with its source so the LLM can cite it.
    """
    parts = []
    for i, chunk in enumerate(chunks, 1):
        source_label = (
            f"[{i}] {chunk['source_type'].upper()} — "
            f"{chunk['book_title']} "
            f"(page {chunk['page'] if chunk['page'] != -1 else 'n/a'}) "
            f"score: {chunk['score']}"
        )
        parts.append(f"{source_label}\n{chunk['text']}")

    return "\n\n---\n\n".join(parts)

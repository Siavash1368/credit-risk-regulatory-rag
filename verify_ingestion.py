"""
verify_ingestion.py
===================
Run this after ingestion to sanity-check your three collections.

Usage:
    python verify_ingestion.py
    python verify_ingestion.py --query "probability of default logistic regression"
"""

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))

from config.settings import CHROMA_PERSIST_DIR, COLLECTION_NAMES, EMBEDDING_MODEL


def verify(query: str | None = None) -> None:
    import chromadb
    from sentence_transformers import SentenceTransformer

    client = chromadb.PersistentClient(path=str(CHROMA_PERSIST_DIR))
    model  = SentenceTransformer(EMBEDDING_MODEL)

    print("\n── Collection sizes ─────────────────────────────────────────")
    collections = {}
    for source_type, name in COLLECTION_NAMES.items():
        try:
            col = client.get_collection(name)
            count = col.count()
            print(f"  {source_type:<15} → {name}: {count} chunks")
            collections[source_type] = col
        except Exception as e:
            print(f"  {source_type:<15} → NOT FOUND ({e})")

    if not query:
        # Show 2 random chunks per collection
        print("\n── Sample chunks (first 2 per collection) ───────────────────")
        for source_type, col in collections.items():
            print(f"\n  [{source_type.upper()}]")
            results = col.get(limit=2, include=["documents", "metadatas"])
            for doc, meta in zip(results["documents"], results["metadatas"]):
                print(f"    Book:    {meta.get('book_title', '?')}")
                print(f"    Chapter: {meta.get('chapter', '?')}")
                print(f"    Page:    {meta.get('page', '?')}")
                print(f"    Text:    {doc[:200]}...")
                print()
    else:
        # Run a semantic search against all three collections
        print(f"\n── Query: '{query}' ─────────────────────────────────────────")
        embedding = model.encode([query], normalize_embeddings=True).tolist()
        for source_type, col in collections.items():
            print(f"\n  [{source_type.upper()}] top-2 results:")
            results = col.query(
                query_embeddings=embedding,
                n_results=2,
                include=["documents", "metadatas", "distances"],
            )
            for doc, meta, dist in zip(
                results["documents"][0],
                results["metadatas"][0],
                results["distances"][0],
            ):
                print(f"    Score:   {1 - dist:.3f}  (book: {meta.get('book_title','?')})")
                print(f"    Text:    {doc[:250]}...")
                print()


if __name__ == "__main__":
    import argparse
    p = argparse.ArgumentParser()
    p.add_argument("--query", type=str, default=None,
                   help="Run a semantic search across all three collections.")
    args = p.parse_args()
    verify(query=args.query)

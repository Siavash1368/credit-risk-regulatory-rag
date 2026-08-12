"""
ingestion/chunker.py
====================
Step 3: Split parsed pages into token-sized chunks.
Step 4: Attach rich metadata to every chunk.

Output chunk format:
    {
        "text":        str,     # the actual chunk content
        "source_type": str,     # "methodology" | "regulation" | "data"
        "kb_target":   str,     # which Chroma collection this goes into
        "book_title":  str,     # inferred from filename
        "chapter":     str,     # inferred where possible
        "page":        int | None,
        "source":      str,     # original file path
        "file_type":   str,
        "chunk_index": int,     # position within the source document
    }
"""

import re
from pathlib import Path
from typing import Iterator

from config.settings import CHUNK_CONFIG, COLLECTION_NAMES


# ── Token-aware splitter (no heavy deps) ─────────────────────────────────────
# Approximate: 1 token ≈ 4 characters for English financial text.
# Replace with tiktoken if you want exact GPT token counts.

def _approx_tokens(text: str) -> int:
    return len(text) // 4


def _split_into_chunks(text: str, chunk_size: int, overlap: int) -> list[str]:
    """
    Splits text by sentence boundaries first, then merges into chunks
    that respect chunk_size (in tokens) with overlap.
    """
    # Split on sentence-ending punctuation followed by whitespace
    sentences = re.split(r"(?<=[.!?])\s+", text)

    chunks: list[str] = []
    current: list[str] = []
    current_tokens = 0

    for sentence in sentences:
        s_tokens = _approx_tokens(sentence)

        if current_tokens + s_tokens > chunk_size and current:
            chunk_text = " ".join(current)
            chunks.append(chunk_text)

            # Overlap: keep last N tokens worth of sentences
            overlap_sentences: list[str] = []
            overlap_tokens = 0
            for s in reversed(current):
                t = _approx_tokens(s)
                if overlap_tokens + t <= overlap:
                    overlap_sentences.insert(0, s)
                    overlap_tokens += t
                else:
                    break
            current = overlap_sentences
            current_tokens = overlap_tokens

        current.append(sentence)
        current_tokens += s_tokens

    if current:
        chunks.append(" ".join(current))

    return [c.strip() for c in chunks if len(c.strip()) > 40]


# ── Metadata helpers ──────────────────────────────────────────────────────────

def _infer_book_title(source_path: str) -> str:
    """Best-effort: extract a human-readable title from the file/folder path."""
    p = Path(source_path)
    # Use parent folder name if it looks like a book title
    parent = p.parent.name
    stem = p.stem

    # Strip common junk prefixes from saved filenames
    clean = re.sub(r"^\[.*?\]\s*", "", stem)   # remove "[Wiley & SAS...]" prefix
    clean = re.sub(r"_+", " ", clean).strip()
    return clean if clean else parent


def _infer_chapter(text: str) -> str:
    """Look for a chapter heading in the first 300 chars of the chunk."""
    header_match = re.match(
        r"^(Chapter\s+\d+[\w\s\-:,]+|Section\s+\d+[\w\s\-:,]+|\d+\.\s+[\w\s\-:,]+)",
        text[:300],
        re.IGNORECASE,
    )
    if header_match:
        return header_match.group(0).strip()[:120]
    # Fall back to first line if it looks like a heading (short, no period)
    first_line = text.splitlines()[0].strip() if text.strip() else ""
    if first_line and len(first_line) < 100 and "." not in first_line:
        return first_line
    return "unknown"


# ── Public API ────────────────────────────────────────────────────────────────

def chunk_pages(pages: list[dict], source_type: str) -> list[dict]:
    """
    Takes the output of parsers.parse_file() and returns a list of
    fully-tagged chunks ready for embedding.

    Args:
        pages:       list of page dicts from the parser
        source_type: "methodology" | "regulation" | "data"
    """
    cfg = CHUNK_CONFIG[source_type]
    chunk_size = cfg["chunk_size"]
    overlap    = cfg["chunk_overlap"]
    kb_target  = COLLECTION_NAMES[source_type]

    all_chunks: list[dict] = []
    global_idx = 0

    for page in pages:
        raw_text = page["text"]
        if not raw_text.strip():
            continue

        splits = _split_into_chunks(raw_text, chunk_size, overlap)

        for split in splits:
            chunk = {
                # Content
                "text": split,

                # Routing
                "source_type": source_type,
                "kb_target":   kb_target,

                # Provenance
                "book_title":  _infer_book_title(page["source"]),
                "chapter":     _infer_chapter(split),
                "page":        page.get("page"),
                "source":      page["source"],
                "file_type":   page["file_type"],

                # Position
                "chunk_index": global_idx,
            }
            all_chunks.append(chunk)
            global_idx += 1

    return all_chunks

"""
ingestion/pipeline.py
=====================
Orchestrates all 6 ingestion steps for every source folder.

Run directly:
    python -m ingestion.pipeline

Or import and call run_ingestion() from your own script.
"""

from __future__ import annotations

import sys
from pathlib import Path

# ── Make sure project root is on sys.path when run directly ──────────────────
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from config.settings import EXTRA_HTML_FILES, SOURCE_FOLDERS, SUPPORTED_EXTENSIONS
try:
    from config.settings import EXTRA_TEXT_FILES
except ImportError:
    EXTRA_TEXT_FILES = {}
from ingestion.chunker import chunk_pages
from ingestion.embedder import collection_stats, embed_and_store
from ingestion.parsers import parse_file

try:
    from rich.console import Console
    from rich.progress import BarColumn, Progress, SpinnerColumn, TextColumn
    from rich.table import Table
    console = Console()
    RICH = True
except ImportError:
    RICH = False


def _log(msg: str) -> None:
    if RICH:
        console.print(msg)
    else:
        print(msg)


def _collect_files(source_type: str) -> list[Path]:
    """Return all supported files for a given KB type."""
    allowed_exts = set(SUPPORTED_EXTENSIONS[source_type])
    files: list[Path] = []

    for folder in SOURCE_FOLDERS.get(source_type, []):
        folder = Path(folder)
        if not folder.exists():
            _log(f"  [yellow]⚠ Folder not found, skipping: {folder}[/yellow]" if RICH
                 else f"  WARNING: Folder not found, skipping: {folder}")
            continue
        for f in sorted(folder.rglob("*")):
            if f.is_file() and f.suffix.lower() in allowed_exts:
                files.append(f)

    # Extra standalone HTML files
    for f in EXTRA_HTML_FILES.get(source_type, []):
        f = Path(f)
        if f.exists():
            files.append(f)
        else:
            _log(f"  [yellow]⚠ Extra file not found: {f}[/yellow]" if RICH
                 else f"  WARNING: Extra file not found: {f}")

    # Extra standalone text files
    for f in EXTRA_TEXT_FILES.get(source_type, []):
        f = Path(f)
        if f.exists():
            files.append(f)
        else:
            _log(f"  [yellow]⚠ Extra file not found: {f}[/yellow]" if RICH
                 else f"  WARNING: Extra file not found: {f}")

    return files


def ingest_source_type(source_type: str, dry_run: bool = False) -> dict:
    """
    Run the full 6-step pipeline for one KB type.
    Returns summary stats.
    """
    _log(f"\n{'='*60}")
    _log(f"  KB type: [bold]{source_type.upper()}[/bold]" if RICH
         else f"  KB type: {source_type.upper()}")

    files = _collect_files(source_type)
    _log(f"  Found {len(files)} file(s)")

    total_pages  = 0
    total_chunks = 0
    total_stored = 0
    errors: list[str] = []

    for file_path in files:
        try:
            # ── Step 1 & 2: Parse + clean ─────────────────────────────────
            pages = parse_file(file_path)
            total_pages += len(pages)

            # ── Step 3 & 4: Chunk + tag ───────────────────────────────────
            chunks = chunk_pages(pages, source_type)
            total_chunks += len(chunks)

            if dry_run:
                _log(f"    [DRY RUN] {file_path.name}: {len(pages)} pages → {len(chunks)} chunks")
                continue

            # ── Step 5 & 6: Embed + store ─────────────────────────────────
            stored = embed_and_store(chunks)
            total_stored += stored

            _log(f"    ✓ {file_path.name}: {len(pages)} pages → {len(chunks)} chunks → {stored} stored")

        except Exception as e:
            msg = f"    ✗ {file_path.name}: {e}"
            _log(msg)
            errors.append(msg)

    return {
        "source_type": source_type,
        "files":       len(files),
        "pages":       total_pages,
        "chunks":      total_chunks,
        "stored":      total_stored,
        "errors":      errors,
    }


def run_ingestion(
    source_types: list[str] | None = None,
    dry_run: bool = False,
) -> None:
    """
    Run the full ingestion pipeline.

    Args:
        source_types: which KBs to ingest (default: all three)
        dry_run:      parse + chunk but skip embedding/storing
    """
    if source_types is None:
        source_types = ["regulation", "methodology", "data", "notebooks"]
        # regulation first — it's smaller and lets you verify the setup fast

    _log("\n[bold cyan]Credit Risk RAG — Ingestion Pipeline[/bold cyan]" if RICH
         else "\nCredit Risk RAG — Ingestion Pipeline")
    if dry_run:
        _log("[yellow]DRY RUN MODE — nothing will be stored[/yellow]" if RICH
             else "DRY RUN MODE — nothing will be stored")

    summaries = []
    for st in source_types:
        summary = ingest_source_type(st, dry_run=dry_run)
        summaries.append(summary)

    # ── Final summary table ───────────────────────────────────────────────────
    _log("\n")
    if RICH:
        table = Table(title="Ingestion Summary")
        table.add_column("KB type",  style="cyan")
        table.add_column("Files",    justify="right")
        table.add_column("Pages",    justify="right")
        table.add_column("Chunks",   justify="right")
        table.add_column("Stored",   justify="right")
        table.add_column("Errors",   justify="right", style="red")
        for s in summaries:
            table.add_row(
                s["source_type"], str(s["files"]), str(s["pages"]),
                str(s["chunks"]), str(s["stored"]), str(len(s["errors"])),
            )
        console.print(table)
    else:
        print(f"{'KB':<15} {'Files':>6} {'Pages':>7} {'Chunks':>8} {'Stored':>8} {'Errors':>7}")
        print("-" * 55)
        for s in summaries:
            print(f"{s['source_type']:<15} {s['files']:>6} {s['pages']:>7} "
                  f"{s['chunks']:>8} {s['stored']:>8} {len(s['errors']):>7}")

    if not dry_run:
        _log("\nVector store stats (all collections):")
        for name, count in collection_stats().items():
            _log(f"  {name}: {count} chunks")


# ── CLI entry point ───────────────────────────────────────────────────────────
if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="Ingest credit risk documents into ChromaDB")
    parser.add_argument(
        "--kb", nargs="+",
        choices=["methodology", "regulation", "data", "notebooks"],
        default=None,
        help="Which KB(s) to ingest. Default: all four.",
    )
    parser.add_argument(
        "--dry-run", action="store_true",
        help="Parse and chunk but do not embed or store.",
    )
    args = parser.parse_args()
    run_ingestion(source_types=args.kb, dry_run=args.dry_run)

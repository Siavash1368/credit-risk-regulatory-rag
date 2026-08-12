"""
ingestion/ingestion_log.py
==========================
Tracks which files have been ingested into each KB collection.
Stored as ingestion_log.json in the project root.

Log format:
{
  "methodology": {
    "C:/path/to/Baesens.pdf": {
      "file_hash":    "md5 of file contents",
      "file_size":    13336530,
      "modified":     "2026-06-06T12:04:00",
      "ingested_at":  "2026-06-08T14:23:00",
      "chunks":       686,
      "status":       "ok"
    },
    ...
  },
  "regulation": { ... },
  "data":        { ... },
  "notebooks":   { ... }
}
"""

from __future__ import annotations

import hashlib
import json
from datetime import datetime
from pathlib import Path

LOG_PATH = Path("./ingestion_log.json")


def _load() -> dict:
    if LOG_PATH.exists():
        try:
            return json.loads(LOG_PATH.read_text(encoding="utf-8"))
        except Exception:
            return {}
    return {}


def _save(log: dict) -> None:
    LOG_PATH.write_text(
        json.dumps(log, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )


def _file_hash(path: Path) -> str:
    """MD5 of file contents — changes if file is modified."""
    h = hashlib.md5()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def needs_ingestion(path: Path, source_type: str) -> bool:
    """
    Returns True if the file needs to be ingested:
    - Never seen before
    - File has changed since last ingestion (different hash)
    """
    log = _load()
    kb_log = log.get(source_type, {})
    entry = kb_log.get(str(path))

    if entry is None:
        return True  # never ingested

    # Check if file changed
    try:
        current_hash = _file_hash(path)
        return current_hash != entry.get("file_hash", "")
    except Exception:
        return True  # can't read file → try again


def mark_ingested(
    path: Path,
    source_type: str,
    chunks: int,
    status: str = "ok",
) -> None:
    """Record a successfully ingested file in the log."""
    log = _load()
    if source_type not in log:
        log[source_type] = {}

    try:
        file_hash = _file_hash(path)
        file_size = path.stat().st_size
        modified  = datetime.fromtimestamp(
            path.stat().st_mtime
        ).isoformat(timespec="seconds")
    except Exception:
        file_hash = ""
        file_size = 0
        modified  = ""

    log[source_type][str(path)] = {
        "file_hash":   file_hash,
        "file_size":   file_size,
        "modified":    modified,
        "ingested_at": datetime.now().isoformat(timespec="seconds"),
        "chunks":      chunks,
        "status":      status,
    }
    _save(log)


def mark_failed(path: Path, source_type: str, error: str) -> None:
    """Record a failed ingestion attempt."""
    log = _load()
    if source_type not in log:
        log[source_type] = {}

    log[source_type][str(path)] = {
        "file_hash":   "",
        "file_size":   0,
        "modified":    "",
        "ingested_at": datetime.now().isoformat(timespec="seconds"),
        "chunks":      0,
        "status":      f"error: {error[:200]}",
    }
    _save(log)


def get_log_summary() -> dict:
    """Return a summary of the ingestion log for display."""
    log = _load()
    summary = {}
    for kb, files in log.items():
        total_chunks = sum(f.get("chunks", 0) for f in files.values())
        ok_files     = sum(1 for f in files.values() if f.get("status") == "ok")
        err_files    = sum(1 for f in files.values() if "error" in f.get("status", ""))
        summary[kb]  = {
            "total_files":  len(files),
            "ok_files":     ok_files,
            "error_files":  err_files,
            "total_chunks": total_chunks,
        }
    return summary


def print_full_log() -> None:
    """Print the complete ingestion log in a readable format."""
    log = _load()
    if not log:
        print("No ingestion log found — nothing ingested yet.")
        return

    for kb, files in sorted(log.items()):
        print(f"\n{'='*60}")
        print(f"  KB: {kb.upper()}")
        print(f"{'='*60}")
        for path, info in sorted(files.items()):
            name   = Path(path).name
            status = info.get("status", "?")
            chunks = info.get("chunks", 0)
            ts     = info.get("ingested_at", "?")
            size   = info.get("file_size", 0)
            size_mb = f"{size/1_000_000:.1f}MB" if size else "?"
            icon   = "✓" if status == "ok" else "✗"
            print(f"  {icon} {name}")
            print(f"      chunks: {chunks}  |  size: {size_mb}  |  ingested: {ts}")
            if "error" in status:
                print(f"      ERROR: {status}")

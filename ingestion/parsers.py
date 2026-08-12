"""
ingestion/parsers.py
====================
Step 1: Extract raw text from PDF, HTML, CSV, XLSX, TXT, PY, IPYNB.
Step 2: Basic cleaning (headers/footers, page numbers, ligatures).

PDF strategy (automatic fallback):
  1. Try PyMuPDF direct text extraction (fast, works for digital PDFs)
  2. If page yields < 40 chars, try PyMuPDF's built-in OCR layer
  3. If still empty, flag as image-based (requires external OCR tool)

Each parser returns a list of dicts:
    {
        "text":      str,
        "page":      int | None,
        "source":    str,
        "file_type": str,
    }
"""

import json
import re
from pathlib import Path


def _pdf_pages(path: Path) -> list[dict]:
    try:
        import fitz  # PyMuPDF
    except ImportError:
        raise ImportError("Run: pip install pymupdf")

    doc = fitz.open(str(path))
    pages = []
    image_page_count = 0

    for i, page in enumerate(doc, start=1):
        # --- attempt 1: direct text layer ---
        text = page.get_text("text")
        text = _clean(text)

        # --- attempt 2: textpage with blocks (catches some edge cases) ---
        if len(text.strip()) < 40:
            blocks = page.get_text("blocks")
            text = _clean(" ".join(b[4] for b in blocks if isinstance(b[4], str)))

        # --- attempt 3: check if page has an embedded text layer at all ---
        if len(text.strip()) < 40:
            # Page is likely a scanned image — count and skip for now
            image_page_count += 1
            continue

        pages.append({
            "text": text,
            "page": i,
            "source": str(path),
            "file_type": "pdf",
        })

    doc.close()

    # Warn clearly if the PDF looks scanned
    if image_page_count > 0 and len(pages) == 0:
        print(f"    [SCANNED PDF] {path.name}: all {image_page_count} pages are image-based.")
        print(f"    → To extract text, open in Adobe Acrobat and run 'Recognize Text' (OCR),")
        print(f"      then save as a new PDF and re-run ingestion.")
    elif image_page_count > 0:
        print(f"    [MIXED PDF] {path.name}: {image_page_count} image-only pages skipped, "
              f"{len(pages)} text pages extracted.")

    return pages


def _html_sections(path: Path) -> list[dict]:
    try:
        from bs4 import BeautifulSoup
    except ImportError:
        raise ImportError("Run: pip install beautifulsoup4 lxml")

    html = path.read_text(encoding="utf-8", errors="replace")
    soup = BeautifulSoup(html, "lxml")

    for tag in soup(["script", "style", "nav", "footer", "header", "aside"]):
        tag.decompose()

    sections = []
    current_title = ""
    current_parts: list[str] = []

    for el in soup.find_all(["h1", "h2", "h3", "p", "li", "pre", "code"]):
        if el.name in ("h1", "h2", "h3"):
            if current_parts:
                text = _clean(" ".join(current_parts))
                if len(text.strip()) > 60:
                    sections.append({
                        "text": f"{current_title}\n{text}",
                        "page": None,
                        "source": str(path),
                        "file_type": "html",
                    })
            current_title = el.get_text(" ", strip=True)
            current_parts = []
        else:
            t = el.get_text(" ", strip=True)
            if t:
                current_parts.append(t)

    if current_parts:
        text = _clean(" ".join(current_parts))
        if len(text.strip()) > 60:
            sections.append({
                "text": f"{current_title}\n{text}",
                "page": None,
                "source": str(path),
                "file_type": "html",
            })

    return sections


def _csv_rows(path: Path) -> list[dict]:
    try:
        import pandas as pd
    except ImportError:
        raise ImportError("Run: pip install pandas")

    for encoding in ["utf-8", "cp1252", "latin-1"]:
        try:
            df = pd.read_csv(path, nrows=5000, encoding=encoding)
            break
        except UnicodeDecodeError:
            continue
    else:
        df = pd.read_csv(path, nrows=5000, encoding="utf-8", errors="replace")
    col_info = []
    for col in df.columns:
        dtype = str(df[col].dtype)
        sample = df[col].dropna().head(3).tolist()
        col_info.append(f"Column: {col} | dtype: {dtype} | samples: {sample}")

    text = f"Data file: {path.name}\n" + "\n".join(col_info)
    return [{"text": text, "page": None, "source": str(path), "file_type": "csv"}]


def _xlsx_sheets(path: Path) -> list[dict]:
    try:
        import pandas as pd
    except ImportError:
        raise ImportError("Run: pip install pandas openpyxl")

    xl = pd.ExcelFile(path, engine="openpyxl")
    pages = []
    for sheet in xl.sheet_names:
        df = xl.parse(sheet, nrows=5000)
        col_info = [
            f"Column: {col} | dtype: {df[col].dtype} | samples: {df[col].dropna().head(3).tolist()}"
            for col in df.columns
        ]
        text = f"File: {path.name} | Sheet: {sheet}\n" + "\n".join(col_info)
        pages.append({"text": text, "page": None, "source": str(path), "file_type": "xlsx"})
    return pages


def _txt_file(path: Path) -> list[dict]:
    text = path.read_text(encoding="utf-8", errors="replace")
    text = _clean(text)
    return [{"text": text, "page": None, "source": str(path), "file_type": "txt"}]


def _py_file(path: Path) -> list[dict]:
    text = path.read_text(encoding="utf-8", errors="replace")
    return [{"text": text, "page": None, "source": str(path), "file_type": "py"}]


def _ipynb_file(path: Path) -> list[dict]:
    nb = json.loads(path.read_text(encoding="utf-8", errors="replace"))
    parts = []
    for cell in nb.get("cells", []):
        src = "".join(cell.get("source", []))
        if src.strip():
            parts.append(src)
    text = "\n\n---\n\n".join(parts)
    return [{"text": text, "page": None, "source": str(path), "file_type": "ipynb"}]


_PARSERS = {
    ".pdf":   _pdf_pages,
    ".html":  _html_sections,
    ".htm":   _html_sections,
    ".csv":   _csv_rows,
    ".xlsx":  _xlsx_sheets,
    ".xls":   _xlsx_sheets,
    ".txt":   _txt_file,
    ".md":    _txt_file,
    ".py":    _py_file,
    ".ipynb": _ipynb_file,
}


def parse_file(path: Path) -> list[dict]:
    ext = path.suffix.lower()
    parser = _PARSERS.get(ext)
    if parser is None:
        raise ValueError(f"Unsupported file type: {ext} ({path.name})")
    return parser(path)


def _clean(text: str) -> str:
    text = text.replace("ﬁ", "fi").replace("ﬂ", "fl").replace("ﬀ", "ff")
    text = text.replace("ﬃ", "ffi").replace("ﬄ", "ffl")
    text = re.sub(r"\n\s*\d{1,4}\s*\n", "\n", text)
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    lines = text.splitlines()
    text = "\n".join(l for l in lines if len(l.strip()) != 0)
    return text.strip()

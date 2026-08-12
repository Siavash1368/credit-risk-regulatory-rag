# Credit Risk RAG — Ingestion Pipeline

## Folder structure

```
credit_risk_rag/
├── config/
│   └── settings.py          ← EDIT THIS FIRST
├── ingestion/
│   ├── parsers.py            Step 1+2: extract & clean text
│   ├── chunker.py            Step 3+4: chunk & tag metadata
│   ├── embedder.py           Step 5+6: embed & store in ChromaDB
│   └── pipeline.py           orchestrator (run this)
├── verify_ingestion.py       sanity-check after ingestion
├── requirements.txt
└── README.md
```

---

## Step-by-step setup

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Edit `config/settings.py`
Set `BASE_DIR` to the folder containing your documents:
```python
BASE_DIR = Path(r"C:\Users\YourName\Documents")
```

### 3. Dry run first (no embedding, just check parsing)
```bash
python -m ingestion.pipeline --dry-run
```
You'll see how many pages and chunks would be produced per file.
Check that your files are found and no parse errors appear.

### 4. Ingest regulation first (smallest KB, fastest to verify)
```bash
python -m ingestion.pipeline --kb regulation
```

### 5. Verify the regulation KB looks correct
```bash
python verify_ingestion.py
python verify_ingestion.py --query "IFRS 9 staging criteria"
```

### 6. Ingest the remaining KBs
```bash
python -m ingestion.pipeline --kb methodology data
```

### 7. Final verification across all three collections
```bash
python verify_ingestion.py --query "probability of default logistic regression"
```

---

## What each step does

| Step | File | What happens |
|------|------|-------------|
| 1 | `parsers.py` | Extract raw text from PDF/HTML/CSV/XLSX/PY |
| 2 | `parsers.py` | Clean ligatures, page numbers, whitespace |
| 3 | `chunker.py` | Split into token-sized chunks (size varies by KB) |
| 4 | `chunker.py` | Attach metadata: source_type, book_title, chapter, page |
| 5 | `embedder.py` | Embed with `bge-large-en-v1.5` (local, no API key) |
| 6 | `embedder.py` | Upsert into the correct ChromaDB collection |

---

## Chunk sizes

| KB | Chunk tokens | Overlap | Why |
|----|-------------|---------|-----|
| Methodology | 512 | 64 | Keeps full code examples / model derivations intact |
| Regulation | 256 | 32 | Clause-level precision — one rule per chunk |
| Data schema | 128 | 16 | Column definitions are short by nature |

---

## Re-running is safe
Ingestion uses deterministic chunk IDs (MD5 of content + path + index).
Re-running will **upsert** (overwrite identical chunks), not duplicate them.

---

## Switching to OpenAI embeddings
In `config/settings.py`, change:
```python
EMBEDDING_MODEL = "text-embedding-3-small"
```
Then in `ingestion/embedder.py`, replace the `SentenceTransformer` block
with an `openai.embeddings.create()` call. The rest of the pipeline is unchanged.

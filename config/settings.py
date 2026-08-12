"""
Central config — import this anywhere in the project.
    from config.settings import *
"""
from pathlib import Path

# ── Root ───────────────────────────────────────────────────────────────
ROOT = Path(__file__).resolve().parent.parent

# ── Data paths ─────────────────────────────────────────────────────────
DATA_RAW        = ROOT / "data" / "raw"
DATA_INTERIM    = ROOT / "data" / "interim"
DATA_PROCESSED  = ROOT / "data" / "processed"
DATA_EXTERNAL   = ROOT / "data" / "external"
DATA_WOE_MAPS   = ROOT / "data" / "woe_maps"
DB_PATH         = ROOT / "data" / "homecredit.duckdb"

# ── Model paths ────────────────────────────────────────────────────────
MODELS_DIR      = ROOT / "models"
LOGISTIC_DIR    = MODELS_DIR / "logistic"
XGBOOST_DIR     = MODELS_DIR / "xgboost"
SURVIVAL_DIR    = MODELS_DIR / "survival"
SCORECARDS_DIR  = MODELS_DIR / "scorecards"

# ── Output paths ───────────────────────────────────────────────────────
OUTPUTS_DIR     = ROOT / "outputs"
FIGURES_DIR     = OUTPUTS_DIR / "figures"
TABLES_DIR      = OUTPUTS_DIR / "tables"
SCORES_DIR      = OUTPUTS_DIR / "scores"
BACKTEST_DIR    = OUTPUTS_DIR / "backtesting"

# ── Reports ────────────────────────────────────────────────────────────
REPORTS_DIR     = ROOT / "reports"
SR117_DIR       = REPORTS_DIR / "sr11_7"

# ── SAS ────────────────────────────────────────────────────────────────
SAS_INPUT_DIR   = ROOT / "sas" / "input"
SAS_OUTPUT_DIR  = ROOT / "sas" / "output"

# ── Modeling constants ─────────────────────────────────────────────────
TARGET          = "TARGET"
ID_COL          = "SK_ID_CURR"
RANDOM_STATE    = 42
TEST_SIZE       = 0.2

FEATURES_APP = [
    "EXT_SOURCE_1", "EXT_SOURCE_2", "EXT_SOURCE_3",
    "credit_income_ratio", "annuity_income_ratio",
    "credit_goods_ratio", "age_years", "employed_years",
    "AMT_CREDIT", "AMT_INCOME_TOTAL", "AMT_ANNUITY",
    "REGION_RATING_CLIENT",
]

FEATURES_BUREAU = [
    "bur_num_credits", "bur_active_credits",
    "bur_max_overdue_days", "bur_avg_utilization",
    "bur_total_overdue_amt", "bur_num_credit_types",
]

FEATURES_BEHAVIORAL = [
    "prev_num_applications", "prev_approved", "prev_refused",
    "pos_max_dpd", "pos_months_with_dpd",
    "cc_avg_utilization", "cc_max_dpd", "cc_months_with_dpd",
]

ALL_FEATURES = FEATURES_APP + FEATURES_BUREAU + FEATURES_BEHAVIORAL

# ── Score calibration (WOE scorecard) ─────────────────────────────────
PDO          = 20     # points to double the odds
TARGET_SCORE = 600    # score at target odds
TARGET_ODDS  = 50     # bads per 100 goods at target score

# ── IV thresholds ──────────────────────────────────────────────────────
IV_USELESS   = 0.02
IV_WEAK      = 0.10
IV_MEDIUM    = 0.30

# ══════════════════════════════════════════════════════════════════════
# RAG Knowledge Base settings (used by ingestion pipeline)
# ══════════════════════════════════════════════════════════════════════

BASE_DIR = Path(r"C:\Users\siava\OneDrive\Desktop\Freid_mac_credit_risk_material")

SOURCE_FOLDERS = {
    "methodology": [BASE_DIR / "Text_book"],
    "regulation":  [BASE_DIR / "Regulation"],
    "data":        [BASE_DIR / "data"],
    "notebooks": [Path(r"C:\Users\siava\OneDrive\Desktop\Credit_risk_knowledge_base\Notebooks\Kaggel_kernels")],
}

EXTRA_HTML_FILES = {
    "methodology": [],
    "regulation":  [],
}

EXTRA_TEXT_FILES = {
    "methodology": [BASE_DIR / "Job_description.txt"],
}

CHROMA_PERSIST_DIR = Path("./chroma_db")

COLLECTION_NAMES = {
    "methodology": "credit_risk_methodology",
    "regulation":  "credit_risk_regulation",
    "data":        "credit_risk_data_schema",
    "notebooks":   "credit_risk_notebooks",
}

EMBEDDING_MODEL = "BAAI/bge-large-en-v1.5"

CHUNK_CONFIG = {
    "methodology": {"chunk_size": 512,  "chunk_overlap": 64},
    "regulation":  {"chunk_size": 256,  "chunk_overlap": 32},
    "data":        {"chunk_size": 128,  "chunk_overlap": 16},
    "notebooks":   {"chunk_size": 256,  "chunk_overlap": 32},
}

SUPPORTED_EXTENSIONS = {
    "methodology": [".pdf", ".html", ".htm", ".py", ".ipynb", ".txt", ".md"],
    "regulation":  [".pdf", ".html", ".htm", ".txt"],
    "data":        [".csv", ".xlsx", ".txt", ".md"],
    "notebooks":   [".ipynb", ".py", ".txt", ".md"],
}

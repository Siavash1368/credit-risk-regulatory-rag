"""
app_streamlit.py - Credit Risk Data Scientist Agent
Run with: streamlit run app_streamlit.py
"""
import sys
import os
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))

try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

import requests
import streamlit as st

from retriever.retriever import retrieve, format_context
from agent.persona import build_prompt, PERSONA_NAME

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY", "")
OPENROUTER_URL     = "https://openrouter.ai/api/v1/chat/completions"
MODEL = "anthropic/claude-sonnet-4"


def call_llm(system_prompt: str, question: str) -> str:
    if not OPENROUTER_API_KEY:
        return "ERROR: OPENROUTER_API_KEY not found in .env file."
    headers = {
        "Authorization": f"Bearer {OPENROUTER_API_KEY}",
        "Content-Type": "application/json",
        "HTTP-Referer": "http://localhost:8501",
        "X-Title": "Credit Risk RAG Agent",
    }
    payload = {
        "model": MODEL,
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user",   "content": question},
        ],
        "max_tokens": 2000,
        "temperature": 0.1,
    }
    try:
        r = requests.post(OPENROUTER_URL, headers=headers, json=payload, timeout=60)
        r.raise_for_status()
        return r.json()["choices"][0]["message"]["content"]
    except requests.exceptions.HTTPError as e:
        return f"ERROR: HTTP {e.response.status_code} — {e.response.text[:300]}"
    except Exception as e:
        return f"ERROR: {e}"


# ── Page config ───────────────────────────────────────────────────────────────
st.set_page_config(
    page_title=PERSONA_NAME,
    page_icon="📊",
    layout="wide",
)

st.title("📊 Credit Risk Data Scientist Agent")
st.caption("Answers grounded in your knowledge base — Baesens, ISLP, CRE, SR 11-7")

# ── Sidebar ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("### Settings")
    kb_filter = st.selectbox(
        "Knowledge base",
        [
            "Auto (recommended)",
            "Methodology only",
            "Regulation only",
            "Data schema only",
            "Methodology + Regulation",
            "All three",
        ],
    )
    n_chunks = st.slider("Chunks retrieved per KB", 2, 10, 5)

    st.markdown("### Model")
    st.code(MODEL)

    st.markdown("### KB stats")
    st.markdown(
        "- Regulation: **1,212** chunks\n"
        "- Methodology: **1,685** chunks\n"
        "- Data schema: **10** chunks\n"
        "- **Total: 2,907 chunks**"
    )

    st.markdown("### Example questions")
    examples = [
        "How do I build a PD model using logistic regression on my data?",
        "What does SR 11-7 require for model validation documentation?",
        "What columns are available in application_train?",
        "What Gini coefficient threshold should I target for a retail scorecard?",
        "Write Python code to train an XGBoost PD model on my data.",
        "Does IFRS 9 require out-of-time validation?",
        "What is Weight of Evidence encoding and when should I use it?",
    ]
    for ex in examples:
        if st.button(ex[:60] + "..." if len(ex) > 60 else ex, use_container_width=True):
            st.session_state.pending_question = ex

    if st.button("🗑 Clear chat", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

# ── Chat history ──────────────────────────────────────────────────────────────
if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# ── Source map ────────────────────────────────────────────────────────────────
source_map = {
    "Auto (recommended)":       None,
    "Methodology only":         ["methodology"],
    "Regulation only":          ["regulation"],
    "Data schema only":         ["data"],
    "Methodology + Regulation": ["methodology", "regulation"],
    "All three":                ["methodology", "regulation", "data"],
}

# ── Handle example button clicks ──────────────────────────────────────────────
if "pending_question" in st.session_state:
    question = st.session_state.pop("pending_question")
    st.session_state.messages.append({"role": "user", "content": question})

    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        with st.spinner("Searching knowledge base and generating answer..."):
            sources  = source_map.get(kb_filter, None)
            chunks   = retrieve(question, n_results=n_chunks, sources=sources)

            if not chunks:
                reply = "No relevant chunks found in the knowledge base."
            else:
                context       = format_context(chunks)
                system_prompt = build_prompt(question, context)
                reply         = call_llm(system_prompt, question)

                citations = "\n\n---\n**Sources retrieved:**\n"
                for i, c in enumerate(chunks, 1):
                    page = c['page'] if c['page'] != -1 else "n/a"
                    citations += (
                        f"{i}. [{c['source_type'].upper()}] "
                        f"{c['book_title']} — page {page} "
                        f"(score: {c['score']})\n"
                    )
                reply += citations

        st.markdown(reply)
        st.session_state.messages.append({"role": "assistant", "content": reply})
    st.rerun()

# ── Chat input ────────────────────────────────────────────────────────────────
if question := st.chat_input("Ask about credit risk modelling, regulation, or your data..."):
    st.session_state.messages.append({"role": "user", "content": question})

    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        with st.spinner("Searching knowledge base and generating answer..."):
            sources  = source_map.get(kb_filter, None)
            chunks   = retrieve(question, n_results=n_chunks, sources=sources)

            if not chunks:
                reply = "No relevant chunks found in the knowledge base."
            else:
                context       = format_context(chunks)
                system_prompt = build_prompt(question, context)
                reply         = call_llm(system_prompt, question)

                citations = "\n\n---\n**Sources retrieved:**\n"
                for i, c in enumerate(chunks, 1):
                    page = c['page'] if c['page'] != -1 else "n/a"
                    citations += (
                        f"{i}. [{c['source_type'].upper()}] "
                        f"{c['book_title']} — page {page} "
                        f"(score: {c['score']})\n"
                    )
                reply += citations

        st.markdown(reply)
        st.session_state.messages.append({"role": "assistant", "content": reply})

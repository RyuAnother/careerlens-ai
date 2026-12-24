import os
from dotenv import load_dotenv

load_dotenv()
APP_NAME = "CareerLens AI"
DEVELOPER = "RIZKI YUDHARAGA"
MAX_MB = 5
MAX_PAGES = 10
MAX_CV_CHARS = 30_000
MIN_JOB_CHARS = 80
MAX_JOB_CHARS = 10_000
MODEL = os.getenv("GEMINI_MODEL", "gemini-3.8-flash")

def api_key() -> str:
    """Ambil API key dari environment atau Streamlit Secrets."""
    key = os.getenv("GEMINI_API_KEY", "").strip()
    if key:
        return key
    try:
        import streamlit as st
        key = str(st.secrets.get("GEMINI_API_KEY", "")).strip()
    except Exception:
        # Aman untuk penggunaan lokal tanpa secrets.toml.
        key = ""
    return key

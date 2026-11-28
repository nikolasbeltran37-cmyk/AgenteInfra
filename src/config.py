"""Configuración central. Todo se lee del .env (nunca hay secretos en el código)."""
import os
from dotenv import load_dotenv

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
OPENAI_BASE_URL = os.getenv("OPENAI_BASE_URL") or None
LLM_MODEL = os.getenv("LLM_MODEL", "gpt-4o-mini")
CLASSIFIER_MODEL = os.getenv("CLASSIFIER_MODEL", "gpt-4o-mini")
EMBEDDING_MODEL = os.getenv("EMBEDDING_MODEL", "text-embedding-3-small")
TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN", "")
TOP_K = int(os.getenv("TOP_K", "4"))
FEWSHOT_MODE = os.getenv("FEWSHOT_MODE", "clasificacion")
FEWSHOT_N = int(os.getenv("FEWSHOT_N", "3"))

CORPUS_DIR = "data/corpus"
CHROMA_DIR = "data/chroma"
BANK_PATH = "data/fewshot_bank.json"
TRACE_PATH = "traces/traces.jsonl"

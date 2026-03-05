import os

# --- Directory Configuration ---
_BASE_DIR = os.path.dirname(__file__)

MARKDOWN_DIR = os.path.join(_BASE_DIR, "markdown_docs")
PARENT_STORE_PATH = os.path.join(_BASE_DIR, "parent_store")
QDRANT_DB_PATH = os.path.join(_BASE_DIR, "qdrant_db")

# --- Qdrant Configuration ---
CHILD_COLLECTION = "document_child_chunks"
SPARSE_VECTOR_NAME = "sparse"

# --- Model Configuration ---
# DENSE_MODEL = "sentence-transformers/all-mpnet-base-v2"
DENSE_MODEL = "BAAI/bge-small-en-v1.5" # Switched to FastEmbed supported model
SPARSE_MODEL = "Qdrant/bm25"

# LLM Provider: "ollama" or "qwen"
LLM_PROVIDER = "qwen"

# Ollama Settings
OLLAMA_MODEL = "qwen3:4b-instruct-2507-q4_K_M"

# Qwen (DashScope) Settings
# Get your API key from https://bailian.console.aliyun.com/
QWEN_API_KEY = os.getenv("DASHSCOPE_API_KEY", "sk-658a529a154548118cffe0724e01c195")
QWEN_BASE_URL = "https://dashscope.aliyuncs.com/compatible-mode/v1"
QWEN_MODEL_NAME = "qwen-plus" # Options: qwen-turbo, qwen-plus, qwen-max

LLM_MODEL = OLLAMA_MODEL if LLM_PROVIDER == "ollama" else QWEN_MODEL_NAME
LLM_TEMPERATURE = 0

# --- Agent Configuration ---
MAX_TOOL_CALLS = 8
MAX_ITERATIONS = 10
BASE_TOKEN_THRESHOLD = 2000
TOKEN_GROWTH_FACTOR = 0.9

# --- Text Splitter Configuration ---
CHILD_CHUNK_SIZE = 500
CHILD_CHUNK_OVERLAP = 100
MIN_PARENT_SIZE = 2000
MAX_PARENT_SIZE = 4000
HEADERS_TO_SPLIT_ON = [
    ("#", "H1"),
    ("##", "H2"),
    ("###", "H3")
]

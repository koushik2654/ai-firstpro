"""Configuration management for the application."""
import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

# Base directories
BASE_DIR = Path(__file__).parent.parent
DATA_DIR = BASE_DIR / "data"
UPLOADS_DIR = DATA_DIR / "uploads"
CHROMA_DIR = DATA_DIR / "chroma_db"

# Create directories if they don't exist
UPLOADS_DIR.mkdir(parents=True, exist_ok=True)
CHROMA_DIR.mkdir(parents=True, exist_ok=True)

# Ollama Configuration
OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "mistral")

# Application Configuration
APP_NAME = os.getenv("APP_NAME", "AI Q&A System")
DEBUG = os.getenv("DEBUG", "false").lower() == "true"

# LLM Configuration
LLM_TEMPERATURE = 0.7
LLM_MAX_TOKENS = 512
LLM_TOP_P = 0.9

# Embedding Configuration
EMBEDDING_MODEL = "all-MiniLM-L6-v2"
CHUNK_SIZE = 500
CHUNK_OVERLAP = 50

# Vector DB Configuration
PERSIST_DIRECTORY = str(CHROMA_DIR)
COLLECTION_NAME = "documents"

# Retrieval Configuration
TOP_K_RESULTS = 3
SIMILARITY_THRESHOLD = 0.5

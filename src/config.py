"""
Project Configuration

Stores project paths and environment configuration.
"""

from pathlib import Path
import os

from dotenv import load_dotenv

from src.constants import (
    CHROMA_COLLECTION,
    DEFAULT_GEMINI_CHAT_MODEL,
    DEFAULT_GEMINI_EMBEDDING_MODEL,
)

# ===================================
# Root Directory
# ===================================

ROOT_DIR = Path(__file__).resolve().parent.parent

# ===================================
# Load .env
# ===================================

load_dotenv(ROOT_DIR / ".env")

# ===================================
# Project Directories
# ===================================

DATA_DIR = ROOT_DIR / "data"
DOCS_DIR = ROOT_DIR / "docs"
TESTS_DIR = ROOT_DIR / "tests"

# ===================================
# Dataset
# ===================================

FOOD_DATASET_PATH = DATA_DIR / "raw" / "FoodDataSet.json"

# ===================================
# ChromaDB
# ===================================

CHROMA_DB_PATH = ROOT_DIR / "chroma_db"

# ===================================
# Gemini Configuration
# ===================================

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

CHAT_MODEL = os.getenv(
    "GEMINI_CHAT_MODEL",
    DEFAULT_GEMINI_CHAT_MODEL,
)

EMBEDDING_MODEL = os.getenv(
    "GEMINI_EMBEDDING_MODEL",
    DEFAULT_GEMINI_EMBEDDING_MODEL,
)

CHROMA_COLLECTION_NAME = os.getenv(
    "CHROMA_COLLECTION",
    CHROMA_COLLECTION,
)

# ===================================
# Search Configuration
# ===================================

TOP_K = int(os.getenv("TOP_K", "5"))


# """
# Project Configuration

# Stores project paths and environment configuration.
# """
# from src.constants import (
#     DEFAULT_COLLECTION_NAME,
#     DEFAULT_GEMINI_CHAT_MODEL,
#     DEFAULT_GEMINI_EMBEDDING_MODEL,
# )

# from pathlib import Path
# import os

# from dotenv import load_dotenv

# # Load environment variables
# load_dotenv()

# # ===================================
# # Root Directory
# # ===================================

# ROOT_DIR = Path(__file__).resolve().parent.parent

# # ===================================
# # Project Directories
# # ===================================

# DATA_DIR = ROOT_DIR / "data"

# DOCS_DIR = ROOT_DIR / "docs"

# TESTS_DIR = ROOT_DIR / "tests"

# # ===================================
# # Dataset
# # ===================================

# # FOOD_DATASET_PATH = DATA_DIR / "FoodDataSet.json"
# FOOD_DATASET_PATH = DATA_DIR / "raw" / "FoodDataSet.json"

# # ===================================
# # ChromaDB
# # ===================================

# CHROMA_DB_PATH = ROOT_DIR / "chroma_db"

# # ===================================
# # Environment Variables
# # ===================================
# GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

# CHAT_MODEL = os.getenv(
#     "GEMINI_CHAT_MODEL",
#     DEFAULT_GEMINI_CHAT_MODEL,
# )

# EMBEDDING_MODEL = os.getenv(
#     "GEMINI_EMBEDDING_MODEL",
#     DEFAULT_GEMINI_EMBEDDING_MODEL,
# )

# CHROMA_COLLECTION_NAME = os.getenv(
#     "CHROMA_COLLECTION",
#     DEFAULT_COLLECTION_NAME,
# )
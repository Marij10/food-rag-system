"""
Project Constants

Central location for reusable constants used throughout the project.
"""

# ==============================
# Application
# ==============================

APP_NAME = "Food RAG System"
APP_VERSION = "1.0.0"

# ==============================
# Dataset
# ==============================

DATASET_FILENAME = "FoodDataSet.json"

# ==============================
# ChromaDB
# ==============================

CHROMA_COLLECTION = "food_collection"

# ==============================
# Search
# ==============================

DEFAULT_TOP_K = 5
MAX_TOP_K = 20

# ==============================
# Gemini Defaults
# ==============================

DEFAULT_GEMINI_CHAT_MODEL = "gemini-2.5-flash"
DEFAULT_GEMINI_EMBEDDING_MODEL = "gemini-embedding-001"
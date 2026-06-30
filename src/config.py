"""
Project Configuration

Stores project paths and environment configuration.
"""

from pathlib import Path
import os

from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# ===================================
# Root Directory
# ===================================

ROOT_DIR = Path(__file__).resolve().parent.parent

# ===================================
# Project Directories
# ===================================

DATA_DIR = ROOT_DIR / "data"

DOCS_DIR = ROOT_DIR / "docs"

TESTS_DIR = ROOT_DIR / "tests"

# ===================================
# Dataset
# ===================================

# FOOD_DATASET_PATH = DATA_DIR / "FoodDataSet.json"
FOOD_DATASET_PATH = DATA_DIR / "raw" / "FoodDataSet.json"

# ===================================
# ChromaDB
# ===================================

CHROMA_DB_PATH = ROOT_DIR / "chroma_db"

# ===================================
# Environment Variables
# ===================================

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
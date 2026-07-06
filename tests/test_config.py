from src.constants import APP_NAME
from src.config import (
    FOOD_DATASET_PATH,
    CHROMA_DB_PATH,
    GOOGLE_API_KEY,
    CHAT_MODEL,
    EMBEDDING_MODEL,
    CHROMA_COLLECTION_NAME,
)

print("=" * 60)
print("PROJECT CONFIGURATION")
print("=" * 60)

print(f"Application        : {APP_NAME}")
print(f"Dataset            : {FOOD_DATASET_PATH}")
print(f"Chroma DB          : {CHROMA_DB_PATH}")
print(f"Chat Model         : {CHAT_MODEL}")
print(f"Embedding Model    : {EMBEDDING_MODEL}")
print(f"Collection         : {CHROMA_COLLECTION_NAME}")
print(f"API Key Configured : {'Yes' if GOOGLE_API_KEY else 'No'}")
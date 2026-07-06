from src.database.vector_store import VectorStore

db = VectorStore()

print("\nVector Store Test")
print("=" * 60)

print(f"Collection : {db.collection.name}")
print(f"Documents  : {db.collection.count()}")
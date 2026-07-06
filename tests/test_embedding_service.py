


from src.services.ai.embedding_service import GeminiEmbeddingService

service = GeminiEmbeddingService()

print("=" * 60)
print("SINGLE EMBEDDING")
print("=" * 60)

text = (
    "Apple pie is a baked dessert made with apples."
)

embedding = service.embed_text(text)

print(f"Dimensions : {len(embedding)}")

print()

print("=" * 60)
print("BATCH EMBEDDINGS")
print("=" * 60)

texts = [
    "Apple pie",
    "Chocolate cake",
    "Grilled chicken",
]

embeddings = service.embed_batch(texts)

print(f"Generated : {len(embeddings)} embeddings")

for i, vector in enumerate(embeddings, start=1):
    print(f"Embedding {i}: {len(vector)} dimensions")
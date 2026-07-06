from src.rag.rag_pipeline import FoodRAGPipeline

rag = FoodRAGPipeline()

result = rag.ask(
    query="Suggest a healthy chicken dish."
)

print("\nQUESTION")
print(result["query"])

print("\nANSWER")
print(result["answer"])

print("\nRETRIEVED DOCUMENTS")

for i, doc in enumerate(result["retrieved_documents"], start=1):

    print(f"\nDocument {i}")
    print("Food:", doc["metadata"]["name"])
    print("Distance:", round(doc["distance"], 4))
    print("Cuisine:", doc["metadata"]["cuisine"])
    print("Calories:", doc["metadata"]["calories"])
    print("Health:", doc["metadata"]["health_benefits"])
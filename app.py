from src.rag.rag_pipeline import FoodRAGPipeline


def main():

    rag = FoodRAGPipeline()

    print("=" * 60)
    print("🍽️ Food Recommendation Assistant")
    print("Type 'exit' to quit.")
    print("=" * 60)

    while True:

        query = input("\nYou: ").strip()

        if query.lower() in {"exit", "quit"}:
            print("\nGoodbye!")
            break

        if not query:
            continue

        result = rag.ask(query)

        print("\nAssistant:")
        print(result["answer"])


if __name__ == "__main__":
    main()
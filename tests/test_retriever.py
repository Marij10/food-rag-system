from src.retrieval.retriever import FoodRetriever


def main():

    retriever = FoodRetriever()

    query = "healthy chicken dishes"

    results = retriever.search(
        query=query,
        k=5,
    )

    print(results)


if __name__ == "__main__":
    main()
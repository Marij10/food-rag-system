from src.database.vector_store import VectorStore
from src.services.ai.embedding_service import GeminiEmbeddingService
from src.logger import logger

class FoodRetriever:
    """
    Handles semantic retrieval of food documents
    from the vector database.
    """

    def __init__(self):

        self.embedding_service = GeminiEmbeddingService()
        self.vector_store = VectorStore()

        logger.info("Food Retriever initialized.")

    def search(
        self,
        query: str,
        k: int = 5,
    ):
        """
        Retrieve the most relevant food documents
        for a user's query.

        Args:
            query: User search query.
            k: Number of documents to retrieve.

        Returns:
            Raw ChromaDB search results.
        """

        logger.info(
            "Searching for: %s",
            query,
        )

        query_embedding = self.embedding_service.embed_text(query)

        # results = self.vector_store.search(
        #     query_embedding=query_embedding,
        #     n_results=k,
        # )

        results = self.vector_store.search(query_embedding, n_results=k)

        matches = []

        for i in range(len(results["ids"][0])):

            matches.append(
                {
                    "id": results["ids"][0][i],
                    "document": results["documents"][0][i],
                    "metadata": results["metadatas"][0][i],
                    "distance": results["distances"][0][i],
                }
            )

        return matches
        # return results
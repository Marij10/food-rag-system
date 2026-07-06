import chromadb
from typing import List

from src.config import CHROMA_DB_PATH
from src.constants import CHROMA_COLLECTION
from src.logger import logger


class VectorStore:
    """
    Handles all interaction with ChromaDB.
    """

    def __init__(self):
        self.client = chromadb.PersistentClient(
            path=str(CHROMA_DB_PATH)
        )

        self.collection = self.client.get_or_create_collection(
            name=CHROMA_COLLECTION
        )

        logger.info(
            "Connected to ChromaDB collection '%s'.",
            self.collection.name,
        )

    def add_documents(
        self,
        ids: List[str],
        documents: List[str],
        embeddings: List[List[float]],
        metadatas: List[dict],
    ) -> None:
        """
        Add documents to ChromaDB.
        """

        if not (
            len(ids)
            == len(documents)
            == len(embeddings)
            == len(metadatas)
        ):
            raise ValueError(
                "All input lists must have the same length."
            )

        self.collection.add(
            ids=ids,
            documents=documents,
            embeddings=embeddings,
            metadatas=metadatas,
        )

        logger.info(
            "Added %d documents to ChromaDB.",
            len(ids),
        )

    def search(
        self,
        query_embedding: List[float],
        n_results: int = 5,
    ):
        """
        Perform semantic similarity search.
        """

        results = self.collection.query(
            query_embeddings=[query_embedding],
            n_results=n_results,
        )

        logger.info(
            "Retrieved %d similar documents.",
            n_results,
        )

        return results
"""
Food RAG Pipeline

Retrieves relevant food documents from ChromaDB and generates
an answer using Gemini.
"""

from src.retrieval.retriever import FoodRetriever
from src.services.ai.llm_service import GeminiLLMService
from src.logger import logger


class FoodRAGPipeline:
    """
    End-to-end Retrieval Augmented Generation pipeline.
    """

    def __init__(self):

        self.retriever = FoodRetriever()
        self.llm = GeminiLLMService()

        logger.info("Food RAG Pipeline initialized.")

    def ask(
        self,
        query: str,
        top_k: int = 3,
    ) -> dict:
        """
        Retrieve relevant food documents and answer the query.

        Args:
            query:
                User question.

            top_k:
                Number of retrieved documents.

        Returns:
            Dictionary containing:
                - query
                - retrieved_documents
                - prompt
                - answer
        """

        logger.info("User Query: %s", query)

        # ----------------------------------
        # Retrieve documents
        # ----------------------------------

        retrieved_docs = self.retriever.search(
            query=query,
            k=top_k,
        )

        logger.info(
            "Retrieved %d documents.",
            len(retrieved_docs),
        )

        # ----------------------------------
        # Build Context
        # ----------------------------------

        context = "\n\n".join(
            doc["document"]
            for doc in retrieved_docs
        )

        # ----------------------------------
        # Build Prompt
        # ----------------------------------

        prompt = f"""
You are an expert Food Recommendation Assistant.

Your job is to answer ONLY using the information provided in the context.

Instructions:
- Use only the provided context.
- Do not invent foods or nutritional facts.
- If the answer cannot be found in the context, say:
  "I couldn't find that information in the food database."
- If multiple foods match the request:
  - Compare them briefly.
  - Recommend the best option.
  - Explain why.
- Keep answers concise but informative.
- Mention nutrition or health benefits when relevant.

=========================
FOOD DATABASE
=========================

{context}

=========================
USER QUESTION
=========================

{query}

=========================
ANSWER
=========================
"""

        logger.info("Sending prompt to Gemini...")

        # ----------------------------------
        # Generate Answer
        # ----------------------------------

        answer = self.llm.generate(prompt)

        logger.info("Answer generated successfully.")

        return {
            "query": query,
            "retrieved_documents": retrieved_docs,
            "prompt": prompt,
            "answer": answer,
        }

    def _format_context(self, retrieved_docs):

        sections = []

        for i, doc in enumerate(retrieved_docs, start=1):

            m = doc["metadata"]

            sections.append(
                f"""
    ==================================================
    FOOD {i}
    ==================================================

    Name:
    {m["name"]}

    Description:
    {m["description"]}

    Cuisine:
    {m["cuisine"]}

    Cooking Method:
    {m["cooking_method"]}

    Ingredients:
    {m["ingredients"]}

    Health Benefits:
    {m["health_benefits"]}

    Nutrition:
    {m["nutrition"]}

    Taste:
    {m["taste"]}

    Calories:
    {m["calories"]} kcal

    Similarity Distance:
    {doc["distance"]:.4f}
    """
            )

        return "\n\n".join(sections)
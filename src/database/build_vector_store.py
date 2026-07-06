from src.loaders.food_loader import FoodDataLoader
from src.services.ai.embedding_service import GeminiEmbeddingService
from src.database.vector_store import VectorStore
from src.logger import logger


def build_vector_store():
    """
    Loads the food dataset, generates embeddings,
    and stores them in ChromaDB.
    """

    loader = FoodDataLoader()
    foods = loader.load_food_items()

    embedding_service = GeminiEmbeddingService()
    vector_store = VectorStore()

    # --------------------------------------------------------
    # Rebuild Chroma collection
    # --------------------------------------------------------

    try:
        vector_store.client.delete_collection(
            vector_store.collection.name
        )

        logger.info(
            "Deleted existing collection '%s'.",
            vector_store.collection.name,
        )

    except Exception:
        pass

    vector_store.collection = (
        vector_store.client.create_collection(
            name=vector_store.collection.name
        )
    )

    logger.info(
        "Created ChromaDB collection '%s'.",
        vector_store.collection.name,
    )

    # --------------------------------------------------------
    # Prepare documents
    # --------------------------------------------------------

    ids = []
    documents = []
    metadatas = []

    used_ids = {}

    for food in foods:

        food_id = food.food_id

        # Ensure every ID is unique
        if food_id in used_ids:
            used_ids[food_id] += 1
            food_id = f"{food_id}_{used_ids[food_id]}"
        else:
            used_ids[food_id] = 1

        ids.append(food_id)
        documents.append(food.searchable_text)

        metadatas.append(
            {
                "name": food.food_name,
                "description": food.food_description,
                "cuisine": food.cuisine_type,
                "cooking_method": food.cooking_method,
                "ingredients": ", ".join(food.food_ingredients),
                "health_benefits": food.food_health_benefits,

                "nutrition": ", ".join(
                    f"{k}: {v}"
                    for k, v in food.food_nutritional_factors.model_dump().items()
                    if v
                ),

                "taste": food.taste_profile,

                "calories": food.food_calories_per_serving,
            }
        )

    # --------------------------------------------------------
    # Generate embeddings
    # --------------------------------------------------------

    embeddings = embedding_service.embed_batch(documents)

    # --------------------------------------------------------
    # Store in ChromaDB
    # --------------------------------------------------------

    vector_store.add_documents(
        ids=ids,
        documents=documents,
        embeddings=embeddings,
        metadatas=metadatas,
    )

    logger.info("Vector database built successfully.")


if __name__ == "__main__":
    build_vector_store()
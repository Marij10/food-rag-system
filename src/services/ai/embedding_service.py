from google import genai
from google.genai.errors import ClientError
import httpx

from typing import List
import time

from src.config import (
    GOOGLE_API_KEY,
    EMBEDDING_MODEL,
)

from src.logger import logger

class GeminiEmbeddingService:
    """
    Service responsible for generating text embeddings
    using Google's Gemini Embedding API.
    """
    def __init__(self):
        if not GOOGLE_API_KEY:
            raise ValueError(
                "GOOGLE_API_KEY is not configured."
            )

        self.client = genai.Client(api_key=GOOGLE_API_KEY)
        self.model = EMBEDDING_MODEL
        
        logger.info(f"Initialized Embedding Service with model: {self.model}")

    def embed_text(self, text: str) -> List[float]:
        """
        Generate an embedding for a single text string.
        """

        if not text or not text.strip():
            raise ValueError("Input text cannot be empty.")

        return self.embed_batch([text])[0]
            

    def embed_batch(
        self,
        texts: List[str],
    ) -> List[List[float]]:
        """
        Generate embeddings for multiple texts.

        Automatically splits requests into batches of 100
        because Gemini's embedding API has a batch size limit.
        """

        if not texts:
            raise ValueError("Text list cannot be empty.")

        texts = [
            text.strip()
            for text in texts
            if text and text.strip()
        ]

        if not texts:
            raise ValueError("No valid text provided.")

        BATCH_SIZE = 10
        all_embeddings = []

        for start in range(0, len(texts), BATCH_SIZE):

            batch = texts[start:start + BATCH_SIZE]

            logger.info(
                "Embedding batch %d-%d",
                start + 1,
                start + len(batch),
            )

            MAX_RETRIES = 5

            for attempt in range(MAX_RETRIES):

                try:
                    response = self.client.models.embed_content(
                        model=self.model,
                        contents=batch,
                    )

                    break

                except ClientError as e:

                    if e.code == 429:

                        wait_time = 60

                        logger.warning(
                            "Rate limit reached. Waiting %d seconds...",
                            wait_time,
                        )

                        time.sleep(wait_time)

                    else:
                        raise

                except httpx.RemoteProtocolError:

                    wait_time = 5 * (attempt + 1)

                    logger.warning(
                        "Server disconnected. Retrying in %d seconds...",
                        wait_time,
                    )

                    time.sleep(wait_time)

                except httpx.ConnectError:

                    wait_time = 5 * (attempt + 1)

                    logger.warning(
                        "Connection failed. Retrying in %d seconds...",
                        wait_time,
                    )

                    time.sleep(wait_time)

            else:

                raise RuntimeError(
                    "Embedding request failed after multiple retries."
                )
            if (
                response is None
                or not response.embeddings
            ):
                raise RuntimeError(
                    "Gemini returned no embeddings."
                )

            batch_embeddings = [
                item.values
                for item in response.embeddings
            ]

            all_embeddings.extend(batch_embeddings)

        logger.info(
            "Generated %d embeddings.",
            len(all_embeddings),
        )

        return all_embeddings
from google import genai
from google.genai.errors import ServerError
import httpx
import time

from src.config import GOOGLE_API_KEY, CHAT_MODEL
from src.logger import logger


class GeminiLLMService:
    """
    Wrapper around Gemini.
    """

    def __init__(self):

        self.client = genai.Client(
            api_key=GOOGLE_API_KEY
        )

        self.model = CHAT_MODEL

        logger.info(
            "Initialized Gemini model '%s'.",
            self.model,
        )

    def generate(self, prompt: str) -> str:

        retries = 3

        for attempt in range(retries):

            try:

                response = self.client.models.generate_content(
                    model=self.model,
                    contents=prompt,
                )

                return response.text

            except (ServerError, httpx.ConnectError) as e:

                logger.warning(
                    "Gemini request failed (%s). Retry %d/%d",
                    e,
                    attempt + 1,
                    retries,
                )

                if attempt == retries - 1:
                    raise

                time.sleep(3)

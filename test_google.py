from google import genai

from src.config import GOOGLE_API_KEY

client = genai.Client(
    api_key=GOOGLE_API_KEY
)

response = client.models.generate_content(
    model="gemini-2.5-flash-lite",
    contents="Say hello."
)

print(response.text)
from google import genai
from src.config import GOOGLE_API_KEY

client = genai.Client(api_key=GOOGLE_API_KEY)

print("Available models:\n")

for model in client.models.list():
    print(model.name)
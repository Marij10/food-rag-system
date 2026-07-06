from src.services.ai.llm_service import GeminiLLMService

llm = GeminiLLMService()

response = llm.generate(
    "What is Chicken Biryani?"
)

print(response)
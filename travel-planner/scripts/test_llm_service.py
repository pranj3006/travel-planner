from app.services.llm_service import LLMService


llm = LLMService()

response = llm.generate(
    "What are three interesting places to visit in Goa?"
)

print(response)
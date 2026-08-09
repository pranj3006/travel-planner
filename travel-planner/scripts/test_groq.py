from app.services.llm_service import LLMService


llm_service = LLMService()

response = llm_service.test_connection()

print(response)
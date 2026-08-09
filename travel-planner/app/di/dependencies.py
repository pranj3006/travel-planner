from app.services.llm_service import LLMService
from app.services.travel_planning_service import TravelPlanningService

def get_llm_service() -> LLMService:  
    return LLMService()

def get_travel_planning_service() -> TravelPlanningService:
    serv_llm = get_llm_service()

    return TravelPlanningService(
        serv_llm=serv_llm
    )
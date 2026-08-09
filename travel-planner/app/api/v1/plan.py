from fastapi import APIRouter
from app.schemas.travel_planner_request import TravelPlanRequest
from app.schemas.travel_planner_response import TravelPlanResponse, ItineraryDay,TravelPlanLLMResponse
from app.services.travel_planning_service import TravelPlanningService,LLMService

router = APIRouter()

serv_llm = LLMService()

serv_travel_planning = TravelPlanningService(serv_llm=serv_llm)

@router.post("/plan", response_model=TravelPlanLLMResponse)
def create_travel_plan(request: TravelPlanRequest):
    result = serv_travel_planning.create_plan(request)

    return TravelPlanLLMResponse(result=result)
from fastapi import APIRouter, Depends
from app.schemas.travel_planner_request import TravelPlanRequest
from app.schemas.travel_planner_response import TravelPlanResponse, ItineraryDay,TravelPlanLLMResponse
from app.services.travel_planning_service import TravelPlanningService,LLMService
from app.di.dependencies import get_travel_planning_service

router = APIRouter()

serv_llm = LLMService()

serv_travel_planning = TravelPlanningService(serv_llm=serv_llm)

@router.post("/plan", response_model=TravelPlanResponse)
def create_travel_plan(
    request: TravelPlanRequest,
    serv_travel_planning: TravelPlanningService = Depends(get_travel_planning_service)):

    return serv_travel_planning.create_plan_lc(request)
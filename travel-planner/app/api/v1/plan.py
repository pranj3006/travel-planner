from fastapi import APIRouter
from app.schemas.travel_planner_request import TravelPlanRequest
from app.schemas.travel_planner_response import TravelPlanResponse, ItineraryDay
from app.services.travel_planning_service import TravelPlanningService
router = APIRouter()
serv_travel_planning = TravelPlanningService()

@router.post("/plan", response_model=TravelPlanResponse)
def create_travel_plan(request: TravelPlanRequest):
    return serv_travel_planning.create_plan(request)
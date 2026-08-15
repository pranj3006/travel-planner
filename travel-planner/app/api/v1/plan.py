from app.di.dependencies import get_travel_planning_service
from app.schemas.travel_planner_request import TravelPlanRequest
from app.schemas.travel_planner_response import TravelPlanResponse
from app.services.travel_planning_service import TravelPlanningService
from fastapi import APIRouter, Depends

router = APIRouter()


@router.post("/plan", response_model=TravelPlanResponse)
async def create_travel_plan(
    request: TravelPlanRequest,
    serv_travel_planning: TravelPlanningService = Depends(get_travel_planning_service),
):
    return await serv_travel_planning.acreate_plan_lc(request)

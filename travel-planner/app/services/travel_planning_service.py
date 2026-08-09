from app.schemas.travel_planner_request import TravelPlanRequest
from app.schemas.travel_planner_response import TravelPlanResponse, ItineraryDay
from app.services.llm_service import LLMService

class TravelPlanningService:
    def __init__(self, serv_llm: LLMService):
        self.serv_llm: LLMService = serv_llm

    def create_plan(
        self,
        request: TravelPlanRequest,        
    ) -> TravelPlanResponse:

        return TravelPlanResponse(
            destination=request.destination,
            days=[
                {
                    "day": 1,
                    "activities": [
                        "Visit Baga Beach",
                        "Explore Panjim",
                    ],
                }
            ],
            estimated_budget=35000,
        )
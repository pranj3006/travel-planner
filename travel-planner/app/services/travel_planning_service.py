from app.schemas.travel_planner_request import TravelPlanRequest
from app.schemas.travel_planner_response import TravelPlanResponse, ItineraryDay


class TravelPlanningService:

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
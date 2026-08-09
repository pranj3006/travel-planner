from app.schemas.travel_planner_request import TravelPlanRequest
from app.schemas.travel_planner_response import TravelPlanResponse, ItineraryDay
from app.services.llm_service import LLMService
import json

class TravelPlanningService:
    def __init__(self, serv_llm: LLMService):
        self.serv_llm: LLMService = serv_llm

    def create_plan(
        self,
        request: TravelPlanRequest,        
    ) -> TravelPlanResponse:
        
        prompt = self._build_prompt(request)
        raw_response = self.serv_llm.generate_json(prompt)

        data = json.loads(raw_response)

        travel_plan = TravelPlanResponse.model_validate(data)

        return travel_plan
    
    def _build_prompt(self, request: TravelPlanRequest) -> str:
        prompt = f"""
        Create a travel itinerary for the following trip:

        Destination: {request.destination}
        Number of days: {request.days}
        Number of travelers: {request.travelers}
        Budget: {request.budget}
        Interests: {", ".join(request.interests)}

        Return ONLY valid JSON.

        The JSON must have exactly this structure:

        {{
            "destination": "string",
            "days": [
                {{
                    "day": 1,
                    "activities": [
                        "activity 1",
                        "activity 2"
                    ]
                }}
            ],
            "estimated_budget": 0
        }}

        Create a practical day-by-day itinerary.
        Consider the traveler's interests and budget.
        """
        return prompt
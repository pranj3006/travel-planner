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
        prompt = f"""
        Create a travel itinerary for the following trip:

        Destination: {request.destination}
        Number of days: {request.days}
        Number of travelers: {request.travelers}
        Budget: {request.budget}
        Interests: {", ".join(request.interests)}

        Create a practical day-by-day itinerary.
        Consider the traveler's interests and budget.
        """
        return self.serv_llm.generate(prompt)
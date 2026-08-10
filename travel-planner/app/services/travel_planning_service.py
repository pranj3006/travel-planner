from app.prompts.travel_planning import travel_planning_prompt
from app.schemas.travel_planner_request import TravelPlanRequest
from app.schemas.travel_planner_response import TravelPlanResponse
from app.services.llm_service import LLMService


class TravelPlanningService:
    """Service for creating travel plans using LLMs."""

    def __init__(self, serv_llm: LLMService) -> None:
        self.serv_llm: LLMService = serv_llm
        self.prompt = travel_planning_prompt

    def create_plan(
        self,
        request: TravelPlanRequest,
    ) -> TravelPlanResponse:
        """Create a travel plan based on the request."""
        return self.create_plan_lc(request)

    def create_plan_lc(
        self,
        request: TravelPlanRequest,
    ) -> TravelPlanResponse:
        """Create a travel plan using LangChain structured output."""

        return self.serv_llm.generate_travel_plan(
            destination=request.destination,
            days=request.days,
            travelers=request.travelers,
            budget=request.budget,
            interests=", ".join(request.interests),
        )

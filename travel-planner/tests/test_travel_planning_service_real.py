import pytest
from app.core.config import settings
from app.schemas.travel_planner_request import TravelPlanRequest
from app.schemas.travel_planner_response import TravelPlanResponse
from app.services.llm_service import LLMService
from app.services.travel_planning_service import TravelPlanningService


def test_create_plan_with_real_llm() -> None:
    if not settings.groq_api_key or not settings.groq_model:
        pytest.skip("Groq credentials are not configured")

    service = TravelPlanningService(serv_llm=LLMService())
    request = TravelPlanRequest(
        destination="Goa",
        days=2,
        travelers=2,
        budget=40000,
        interests=["beach", "food"],
    )

    response = service.create_plan(request)

    assert isinstance(response, TravelPlanResponse)
    assert response.destination.lower() == "goa"
    assert len(response.days) >= 1
    assert response.estimated_budget >= 0

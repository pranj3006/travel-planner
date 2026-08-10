import pytest
from app.core.config import settings
from app.schemas.travel_planner_response import TravelPlanResponse
from app.services.llm_service import LLMService


def test_generate_travel_plan_with_real_llm() -> None:
    if not settings.groq_api_key or not settings.groq_model:
        pytest.skip("Groq credentials are not configured")

    service = LLMService()
    response = service.generate_travel_plan(
        destination="Goa",
        days=2,
        travelers=2,
        budget=40000,
        interests="beach, food",
    )

    assert isinstance(response, TravelPlanResponse)
    assert response.destination.lower() == "goa"
    assert len(response.days) >= 1
    assert response.estimated_budget >= 0

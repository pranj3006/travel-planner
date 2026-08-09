from unittest.mock import Mock

from app.schemas.travel_planner_request import TravelPlanRequest
from app.schemas.travel_planner_response import TravelPlanResponse
from app.services.llm_service import LLMService
from app.services.travel_planning_service import TravelPlanningService


def test_create_plan_returns_expected_payload() -> None:
    llm_service = Mock(spec=LLMService)
    service = TravelPlanningService(serv_llm=llm_service)
    request = TravelPlanRequest(
        destination="Goa",
        days=3,
        travelers=2,
        budget=50000,
        interests=["beach", "food"],
    )

    response = service.create_plan(request)

    assert isinstance(response, TravelPlanResponse)
    assert response.destination == "Goa"
    assert len(response.days) == 1
    assert response.days[0].day == 1
    assert response.days[0].activities == ["Visit Baga Beach", "Explore Panjim"]
    assert response.estimated_budget == 35000

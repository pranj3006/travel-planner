import json
from unittest.mock import Mock

from fastapi import FastAPI
from fastapi.testclient import TestClient

from app.api.v1 import plan as plan_module
from app.di import dependencies as dependencies_module
from app.schemas.travel_planner_request import TravelPlanRequest
from app.schemas.travel_planner_response import ItineraryDay, TravelPlanResponse
from app.services.llm_service import LLMService
from app.services.travel_planning_service import TravelPlanningService


def test_create_plan_parses_llm_json_and_returns_response() -> None:
    llm_service = Mock(spec=LLMService)
    llm_service.generate_json.return_value = json.dumps(
        {
            "destination": "Goa",
            "days": [{"day": 1, "activities": ["Visit Baga Beach", "Explore Panjim"]}],
            "estimated_budget": 35000,
        }
    )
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
    llm_service.generate_json.assert_called_once()


def test_plan_api_returns_travel_plan_response() -> None:
    fake_service = Mock()
    fake_service.create_plan.return_value = TravelPlanResponse(
        destination="Goa",
        days=[ItineraryDay(day=1, activities=["Visit Baga Beach", "Explore Panjim"])],
        estimated_budget=35000,
    )

    app = FastAPI()
    app.include_router(plan_module.router, prefix="/api/travel-planner")
    app.dependency_overrides[plan_module.get_travel_planning_service] = lambda: fake_service

    client = TestClient(app)

    response = client.post(
        "/api/travel-planner/plan",
        json={
            "destination": "Goa",
            "days": 3,
            "travelers": 2,
            "budget": 50000,
            "interests": ["beach", "food"],
        },
    )

    assert response.status_code == 200
    assert response.json() == {
        "destination": "Goa",
        "days": [
            {
                "day": 1,
                "activities": ["Visit Baga Beach", "Explore Panjim"],
            }
        ],
        "estimated_budget": 35000,
    }
    fake_service.create_plan.assert_called_once()


def test_plan_api_integration_with_dependency_factory() -> None:
    class StubLLMService:
        def __init__(self) -> None:
            self.calls: list[str] = []

        def generate_json(self, prompt: str) -> str:
            self.calls.append(prompt)
            return json.dumps(
                {
                    "destination": "Goa",
                    "days": [{"day": 1, "activities": ["Visit Baga Beach", "Explore Panjim"]}],
                    "estimated_budget": 35000,
                }
            )

    stub_llm_service = StubLLMService()

    def override_travel_planning_service() -> TravelPlanningService:
        return TravelPlanningService(serv_llm=stub_llm_service)

    app = FastAPI()
    app.include_router(plan_module.router, prefix="/api/travel-planner")
    app.dependency_overrides[dependencies_module.get_travel_planning_service] = (
        override_travel_planning_service
    )

    client = TestClient(app)

    response = client.post(
        "/api/travel-planner/plan",
        json={
            "destination": "Goa",
            "days": 3,
            "travelers": 2,
            "budget": 50000,
            "interests": ["beach", "food"],
        },
    )

    assert response.status_code == 200
    assert response.json() == {
        "destination": "Goa",
        "days": [
            {
                "day": 1,
                "activities": ["Visit Baga Beach", "Explore Panjim"],
            }
        ],
        "estimated_budget": 35000,
    }
    assert len(stub_llm_service.calls) == 1

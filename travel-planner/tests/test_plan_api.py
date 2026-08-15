from unittest.mock import AsyncMock, Mock

import pytest
from app.api.v1 import plan as plan_module
from app.core.config import settings
from app.di import dependencies as dependencies_module
from app.schemas.travel_planner_request import TravelPlanRequest
from app.schemas.travel_planner_response import TravelPlanResponse
from app.services.llm_service import LLMService
from app.services.travel_planning_service import TravelPlanningService
from fastapi import FastAPI
from fastapi.testclient import TestClient
from langchain_core.documents import Document


def test_create_plan_lc_uses_structured_output() -> None:
    llm_service = Mock(spec=LLMService)
    expected_response = TravelPlanResponse(
        destination="Goa",
        days=[{"day": 1, "activities": ["Visit Baga Beach", "Explore Panjim"]}],
        estimated_budget=35000,
    )
    llm_service.generate_travel_plan.return_value = expected_response

    service = TravelPlanningService(serv_llm=llm_service)
    request = TravelPlanRequest(
        destination="Goa",
        days=3,
        travelers=2,
        budget=50000,
        interests=["beach", "food"],
    )

    response = service.create_plan_lc(request)

    assert response == expected_response
    llm_service.generate_travel_plan.assert_called_once_with(
        destination="Goa",
        days=3,
        travelers=2,
        budget=50000,
        interests="beach, food",
        context="",
    )


def test_plan_api_integration_with_dependency_factory() -> None:
    class StubLLMService:
        def __init__(self) -> None:
            self.calls: list[dict[str, object]] = []

        async def agenerate_travel_plan(self, **kwargs):
            self.calls.append(kwargs)
            return TravelPlanResponse(
                destination="Goa",
                days=[{"day": 1, "activities": ["Visit Baga Beach", "Explore Panjim"]}],
                estimated_budget=35000,
            )

    stub_llm_service = StubLLMService()
    stub_retriever = Mock()
    stub_retriever.ainvoke = AsyncMock(
        return_value=[Document(page_content="Goa travel guidance", metadata={})]
    )

    def override_travel_planning_service() -> TravelPlanningService:
        return TravelPlanningService(
            serv_llm=stub_llm_service, retriever=stub_retriever
        )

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
    assert stub_llm_service.calls[0]["context"] == "[Document 1]\nGoa travel guidance"
    stub_retriever.ainvoke.assert_awaited_once_with(
        "Travel information for Goa. Trip duration: 3 days. Interests: beach, food."
    )


@pytest.mark.parametrize(
    "use_real_llm",
    [False, True],
    ids=["fake_llm", "real_llm"],
)
def test_create_plan_lc_examples(use_real_llm: bool) -> None:
    if use_real_llm:
        if not settings.groq_api_key or not settings.groq_model:
            pytest.skip("Groq credentials are not configured")

        llm_service = LLMService()
        service = TravelPlanningService(serv_llm=llm_service)
        request = TravelPlanRequest(
            destination="Goa",
            days=2,
            travelers=2,
            budget=40000,
            interests=["beach", "food"],
        )

        response = service.create_plan_lc(request)

        assert isinstance(response, TravelPlanResponse)
        assert response.destination == "Goa"
        assert len(response.days) >= 1
        assert response.estimated_budget >= 0
    else:
        llm_service = Mock(spec=LLMService)
        expected_response = TravelPlanResponse(
            destination="Goa",
            days=[{"day": 1, "activities": ["Visit Baga Beach", "Explore Panjim"]}],
            estimated_budget=35000,
        )
        llm_service.generate_travel_plan.return_value = expected_response

        service = TravelPlanningService(serv_llm=llm_service)
        request = TravelPlanRequest(
            destination="Goa",
            days=3,
            travelers=2,
            budget=50000,
            interests=["beach", "food"],
        )

        response = service.create_plan_lc(request)

        assert response == expected_response

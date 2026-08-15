from unittest.mock import AsyncMock, Mock

import pytest
from app.schemas.travel_planner_request import TravelPlanRequest
from app.schemas.travel_planner_response import TravelPlanResponse
from app.services.travel_planning_service import TravelPlanningService
from langchain_core.documents import Document


class FakeLLMService:
    def __init__(self, response: TravelPlanResponse) -> None:
        self.response = response
        self.calls: list[dict[str, object]] = []

    def generate_travel_plan(self, **kwargs) -> TravelPlanResponse:
        self.calls.append(kwargs)
        return self.response

    async def agenerate_travel_plan(self, **kwargs) -> TravelPlanResponse:
        self.calls.append(kwargs)
        return self.response


def test_create_plan_lc_with_fake_llm() -> None:
    expected = TravelPlanResponse(
        destination="Goa",
        days=[{"day": 1, "activities": ["Visit Baga Beach", "Try local food"]}],
        estimated_budget=35000,
    )
    fake_llm = FakeLLMService(response=expected)
    service = TravelPlanningService(serv_llm=fake_llm)

    request = TravelPlanRequest(
        destination="Goa",
        days=3,
        travelers=2,
        budget=50000,
        interests=["beach", "food"],
    )

    result = service.create_plan_lc(request)

    assert result == expected
    assert fake_llm.calls == [
        {
            "destination": "Goa",
            "days": 3,
            "travelers": 2,
            "budget": 50000,
            "interests": "beach, food",
            "context": "",
        }
    ]


def test_create_plan_delegates_to_create_plan_lc() -> None:
    expected = TravelPlanResponse(
        destination="Goa",
        days=[{"day": 1, "activities": ["Visit Baga Beach"]}],
        estimated_budget=20000,
    )
    fake_llm = FakeLLMService(response=expected)
    service = TravelPlanningService(serv_llm=fake_llm)

    request = TravelPlanRequest(
        destination="Goa",
        days=1,
        travelers=1,
        budget=25000,
        interests=["beach"],
    )

    result = service.create_plan(request)

    assert result == expected
    assert len(fake_llm.calls) == 1


@pytest.mark.asyncio
async def test_acreate_plan_lc_uses_retriever_context() -> None:
    expected = TravelPlanResponse(
        destination="Goa",
        days=[{"day": 1, "activities": ["Visit Baga Beach"]}],
        estimated_budget=20000,
    )
    fake_llm = FakeLLMService(response=expected)
    fake_retriever = Mock()
    fake_retriever.ainvoke = AsyncMock(
        return_value=[Document(page_content="Goa travel guidance", metadata={})]
    )
    service = TravelPlanningService(serv_llm=fake_llm, retriever=fake_retriever)

    request = TravelPlanRequest(
        destination="Goa",
        days=2,
        travelers=2,
        budget=30000,
        interests=["beach", "food"],
    )

    result = await service.acreate_plan_lc(request)

    assert result == expected
    fake_retriever.ainvoke.assert_awaited_once_with(
        "Travel information for Goa. Trip duration: 2 days. Interests: beach, food."
    )
    assert fake_llm.calls == [
        {
            "destination": "Goa",
            "days": 2,
            "travelers": 2,
            "budget": 30000,
            "interests": "beach, food",
            "context": "[Document 1]\nGoa travel guidance",
        }
    ]

from app.schemas.travel_planner_request import TravelPlanRequest
from app.schemas.travel_planner_response import TravelPlanResponse
from app.services.travel_planning_service import TravelPlanningService


class FakeLLMService:
    def __init__(self, response: TravelPlanResponse) -> None:
        self.response = response
        self.calls: list[dict[str, object]] = []

    def generate_travel_plan(self, **kwargs) -> TravelPlanResponse:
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

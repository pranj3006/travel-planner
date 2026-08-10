import pytest
from app.core.exceptions import LLMServiceError
from app.schemas.travel_planner_response import TravelPlanResponse
from app.services import llm_service as llm_module


class FakePrompt:
    def __or__(self, other):
        return other


class FakeStructuredLLM:
    def __init__(self, response: TravelPlanResponse, error: Exception | None = None):
        self.response = response
        self.error = error
        self.invocations: list[dict[str, object]] = []

    def invoke(self, payload: dict[str, object]) -> TravelPlanResponse:
        self.invocations.append(payload)
        if self.error:
            raise self.error
        return self.response


class FakeChatGroq:
    instance: "FakeChatGroq | None" = None
    response = TravelPlanResponse(
        destination="Goa",
        days=[{"day": 1, "activities": ["Visit Baga Beach"]}],
        estimated_budget=25000,
    )
    error: Exception | None = None

    def __init__(self, api_key: str | None, model: str | None, temperature: int | None):
        self.api_key = api_key
        self.model = model
        self.temperature = temperature
        self.structured_llm: FakeStructuredLLM | None = None
        FakeChatGroq.instance = self

    def with_structured_output(self, schema):
        self.schema = schema
        self.structured_llm = FakeStructuredLLM(
            response=self.response, error=self.error
        )
        return self.structured_llm


def test_generate_travel_plan_with_fake_llm(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(llm_module, "ChatGroq", FakeChatGroq)
    monkeypatch.setattr(llm_module, "travel_planning_prompt", FakePrompt())
    FakeChatGroq.error = None

    service = llm_module.LLMService()
    response = service.generate_travel_plan(
        destination="Goa",
        days=3,
        travelers=2,
        budget=50000,
        interests="beach, food",
    )

    assert response.destination == "Goa"
    assert isinstance(response, TravelPlanResponse)
    assert FakeChatGroq.instance is not None
    assert FakeChatGroq.instance.structured_llm is not None
    assert FakeChatGroq.instance.structured_llm.invocations == [
        {
            "destination": "Goa",
            "days": 3,
            "travelers": 2,
            "budget": 50000,
            "interests": "beach, food",
        }
    ]


def test_generate_travel_plan_wraps_provider_error(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setattr(llm_module, "ChatGroq", FakeChatGroq)
    monkeypatch.setattr(llm_module, "travel_planning_prompt", FakePrompt())
    FakeChatGroq.error = RuntimeError("provider down")

    service = llm_module.LLMService()

    with pytest.raises(LLMServiceError) as exc_info:
        service.generate_travel_plan(
            destination="Goa",
            days=3,
            travelers=2,
            budget=50000,
            interests="beach, food",
        )

    assert "Failed to generate travel plan" in str(exc_info.value)
    assert isinstance(exc_info.value.__cause__, RuntimeError)

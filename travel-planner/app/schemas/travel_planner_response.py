"""API schemas for Travel Planner Request."""
from pydantic import BaseModel

class ItineraryDay(BaseModel):
    day: int
    activities: list[str]


class TravelPlanResponse(BaseModel):
    destination: str
    days: list[ItineraryDay]
    estimated_budget: float

class TravelPlanLLMResponse(BaseModel):
    result: str


"""API schemas for Travel Planner Request."""
from pydantic import BaseModel

class TravelPlanRequest(BaseModel):
    destination: str
    days: int
    travelers: int
    budget: float
    interests: list[str]


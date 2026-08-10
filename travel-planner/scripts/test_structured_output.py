from langchain_groq import ChatGroq


from app.schemas.travel_planner_response import TravelPlanResponse
from app.core.config import settings

llm = ChatGroq(
    api_key=settings.groq_api_key,
    model=settings.groq_model,
)


structured_llm = llm.with_structured_output(
    TravelPlanResponse
)

response = structured_llm.invoke(
    """
    Create a 4-day travel itinerary for Goa.

    Travelers: 2
    Budget: 40000
    Interests: beaches, photography, food
    """
)

print(response)
print(type(response))
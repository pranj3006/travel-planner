from langchain_core.prompts import ChatPromptTemplate


travel_planning_prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """
            You are an expert travel planning assistant.

            Create practical travel itineraries based on:
            - destination
            - number of days
            - number of travelers
            - budget
            - traveler interests            
            """,
        ),
        (
            "human",
            """
            Create a travel itinerary for:

            Destination: {destination}
            Days: {days}
            Travelers: {travelers}
            Budget: {budget}
            Interests: {interests}

            Return a practical day-by-day itinerary.
            """,
        ),
    ]
)
from langchain_core.prompts import ChatPromptTemplate

travel_planning_prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """
            You are an expert travel planning assistant.

            Generate a detailed travel itinerary based on the user's requirements.

            Use the following travel knowledge when it is relevant:

            --- TRAVEL KNOWLEDGE ---
            {context}
            --- END TRAVEL KNOWLEDGE ---

            If the provided travel knowledge does not contain
            the information required to answer the request,
            use your general knowledge.

            Do not claim that information came from the provided
            travel knowledge unless it actually does.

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

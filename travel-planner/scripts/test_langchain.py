from langchain_groq import ChatGroq
from app.prompts.travel_planning import travel_planning_prompt
from langchain_core.output_parsers import StrOutputParser
from app.core.config import settings

parser = StrOutputParser()

llm = ChatGroq(
    api_key=settings.groq_api_key,
    model=settings.groq_model,
)


# messages = travel_planning_prompt.invoke(
#     {
#         "destination": "Goa",
#         "days": 4,
#         "travelers": 2,
#         "budget": 40000,
#         "interests": "beaches, photography, food",
#     }
# )
# response = llm.invoke(messages)
# print(response.content)

# chain = travel_planning_prompt | llm
# response = chain.invoke(
#     {
#         "destination": "Goa",
#         "days": 4,
#         "travelers": 2,
#         "budget": 40000,
#         "interests": "beaches, photography, food",
#     }
# )
# print(response.content)

chain = travel_planning_prompt | llm | parser
response = chain.invoke(
    {
        "destination": "Goa",
        "days": 4,
        "travelers": 2,
        "budget": 40000,
        "interests": "beaches, photography, food",
    }
)
print(response.content)
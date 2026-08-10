from app.prompts.travel_planning import travel_planning_prompt


messages = travel_planning_prompt.invoke(
    {
        "destination": "Goa",
        "days": 4,
        "travelers": 2,
        "budget": 40000,
        "interests": "beaches, photography, food",
    }
)

for message in messages.messages:
    print(f"{message.type}:")
    print(message.content)
    print("---")
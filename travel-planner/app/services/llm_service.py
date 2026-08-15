from typing import TypeVar

from app.core.exceptions import LLMServiceError
from app.prompts.travel_planning import travel_planning_prompt
from app.schemas.travel_planner_response import TravelPlanResponse
from langchain_groq import ChatGroq

T = TypeVar("T")


from app.core.config import settings


class LLMService:
    """Service for interacting with the LLM."""

    def __init__(self) -> None:
        self.llm = self._create_llm()
        self.structured_llm = self._create_structured_llm()
        self.chain = self._create_chain()

    def _create_llm(self):
        """Create a Groq LLM client."""
        return ChatGroq(
            api_key=settings.groq_api_key,
            model=settings.groq_model,
            temperature=settings.temprature,
        )

    def _create_structured_llm(self):
        """Create a Groq LLM client with structured output."""
        return self.llm.with_structured_output(TravelPlanResponse)

    def _create_chain(self):
        """Create a Groq chain for structured output."""
        return travel_planning_prompt | self.structured_llm

    def generate_travel_plan(self, **kwargs) -> TravelPlanResponse:
        """Generate a travel plan using the LLM."""
        try:
            return self.chain.invoke(kwargs)
        except Exception as exc:
            raise LLMServiceError("Failed to generate travel plan") from exc

    async def agenerate_travel_plan(self, **kwargs) -> TravelPlanResponse:
        """Generate a travel plan using the LLM."""
        try:
            return await self.chain.ainvoke(kwargs)
        except Exception as exc:
            raise LLMServiceError("Failed to generate travel plan") from exc

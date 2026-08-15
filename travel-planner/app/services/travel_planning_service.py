from app.prompts.travel_planning import travel_planning_prompt
from app.rag.async_retriever import AsyncRetriever
from app.rag.context import build_context
from app.schemas.travel_planner_request import TravelPlanRequest
from app.schemas.travel_planner_response import TravelPlanResponse
from app.services.llm_service import LLMService


class TravelPlanningService:
    """Service for creating travel plans using LLMs."""

    def __init__(
        self,
        serv_llm: LLMService,
        retriever: AsyncRetriever | None = None,
    ) -> None:
        self.serv_llm: LLMService = serv_llm
        self.retriever: AsyncRetriever | None = retriever
        self.prompt = travel_planning_prompt

    def create_plan(
        self,
        request: TravelPlanRequest,
    ) -> TravelPlanResponse:
        """Create a travel plan based on the request."""
        return self.create_plan_lc(request)

    def create_plan_lc(
        self,
        request: TravelPlanRequest,
    ) -> TravelPlanResponse:
        """Create a travel plan using LangChain structured output."""

        return self.serv_llm.generate_travel_plan(
            destination=request.destination,
            days=request.days,
            travelers=request.travelers,
            budget=request.budget,
            interests=", ".join(request.interests),
            context="",
        )

    async def acreate_plan_lc(
        self,
        request: TravelPlanRequest,
    ) -> TravelPlanResponse:
        """Create a travel plan using LangChain structured output."""
        if self.retriever is None:
            raise ValueError("Retriever is required for contextual plan generation.")

        retrieval_query = self._build_retrieval_query(request)
        documents = await self.retriever.ainvoke(retrieval_query)
        print("documents", documents)
        context = build_context(documents)

        return await self.serv_llm.agenerate_travel_plan(
            destination=request.destination,
            days=request.days,
            travelers=request.travelers,
            budget=request.budget,
            interests=", ".join(request.interests),
            context=context,
        )

    @staticmethod
    def _build_retrieval_query(request) -> str:
        interests = ", ".join(request.interests)

        return (
            f"Travel information for {request.destination}. "
            f"Trip duration: {request.days} days. "
            f"Interests: {interests}."
        )

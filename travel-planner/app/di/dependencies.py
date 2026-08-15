from app.db.session import get_db
from app.rag.async_retriever import AsyncRetriever
from app.services.llm_service import LLMService
from app.services.travel_planning_service import TravelPlanningService
from fastapi import Depends
from langchain_huggingface import HuggingFaceEmbeddings
from sqlalchemy.ext.asyncio import AsyncSession


def get_llm_service() -> LLMService:
    return LLMService()


def get_embedding_model() -> HuggingFaceEmbeddings:
    return HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")


def get_retriever(
    session: AsyncSession = Depends(get_db),
) -> AsyncRetriever:
    return AsyncRetriever(
        session=session,
        embedding_model=get_embedding_model(),
        top_k=5,
    )


def get_travel_planning_service(
    serv_llm: LLMService = Depends(get_llm_service),
    retriever: AsyncRetriever = Depends(get_retriever),
) -> TravelPlanningService:
    return TravelPlanningService(serv_llm=serv_llm, retriever=retriever)

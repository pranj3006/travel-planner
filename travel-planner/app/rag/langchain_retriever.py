from app.rag.travel_retriever import TravelRetriever
from langchain_core.documents import Document
from langchain_core.retrievers import BaseRetriever


class LangChainRetriever(BaseRetriever):
    def __init__(self, travel_retriever: TravelRetriever):
        self.travel_retriever = travel_retriever

    def get_relevant_documents(self, query: str) -> list[Document]:
        raise NotImplementedError(
            "Use the async version of this method: aget_relevant_documents"
        )

    async def aget_relevant_documents(self, query: str) -> list[Document]:
        chunks = await self.travel_retriever.retrieve(query)

        return [
            Document(
                page_content=chunk.content,
                metadata=chunk.metadata,
            )
            for chunk in chunks
        ]

from app.models.document_chunks import DocumentChunk
from langchain_core.callbacks import AsyncCallbackManagerForRetrieverRun
from langchain_core.documents import Document
from langchain_core.retrievers import BaseRetriever
from langchain_huggingface import HuggingFaceEmbeddings
from pydantic import ConfigDict
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession


class AsyncRetriever(BaseRetriever):
    """Custom async LangChain retriever backed by PostgreSQL + pgvector."""

    session: AsyncSession
    embedding_model: HuggingFaceEmbeddings
    top_k: int = 5

    model_config = ConfigDict(arbitrary_types_allowed=True)

    def _get_relevant_documents(self, query: str, *, run_manager):
        raise NotImplementedError(
            "This retriever only supports asynchronous operations. "
            "Use ainvoke() instead."
        )

    async def _aget_relevant_documents(
        self,
        query: str,
        *,
        run_manager: AsyncCallbackManagerForRetrieverRun,
    ) -> list[Document]:

        if not query or not query.strip():
            return []

        if self.top_k <= 0:
            return []

        query_vector = self.embedding_model.embed_query(query)

        distance = DocumentChunk.embedding.cosine_distance(query_vector)

        stmt = select(DocumentChunk).order_by(distance).limit(self.top_k)

        result = await self.session.execute(stmt)

        records = result.scalars().all()

        return [
            Document(
                page_content=record.content,
                metadata=record.chunk_metadata or {},
            )
            for record in records
        ]

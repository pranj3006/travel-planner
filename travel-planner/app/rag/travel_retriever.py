from collections.abc import Sequence

from app.models.document_chunks import DocumentChunk
from langchain_huggingface import HuggingFaceEmbeddings
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession


class TravelRetriever:
    def __init__(
        self,
        session: AsyncSession,
        embedding_model: HuggingFaceEmbeddings,
    ):
        self.session = session
        self.embedding_model = embedding_model

    async def retrieve(
        self,
        query: str,
        top_k: int = 5,
    ) -> Sequence[DocumentChunk]:
        """
        Retrieve the most semantically relevant document chunks
        for the given query using pgvector cosine similarity.
        """

        if not query or not query.strip():
            return []

        if top_k <= 0:
            return []

        # Convert the user query into the same embedding space
        # used when ingesting document chunks.
        query_vector = self.embedding_model.embed_query(query)

        # pgvector cosine distance.
        # Smaller distance = higher semantic similarity.
        distance = DocumentChunk.embedding.cosine_distance(query_vector)

        statement = select(DocumentChunk).order_by(distance).limit(top_k)

        result = await self.session.execute(statement)

        return result.scalars().all()

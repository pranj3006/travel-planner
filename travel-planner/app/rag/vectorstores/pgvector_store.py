import hashlib

from app.models import DocumentChunk
from sqlalchemy import select
from sqlalchemy.orm import Session


class PGVectorStore:
    """Vector store implementation using PostgreSQL + pgvector."""

    def __init__(self, session: Session):
        self.session = session

    async def add_documents(self, chunks, embeddings):
        """Store document chunks and their embeddings."""

        if len(chunks) != len(embeddings):
            raise ValueError("Number of chunks must match number of embeddings.")
        inserted = 0
        skipped = 0

        for chunk, embedding in zip(chunks, embeddings):
            content_hash = hashlib.sha256(
                chunk.page_content.encode("utf-8")
            ).hexdigest()

            result = await self.session.execute(
                select(DocumentChunk.id)
                .where(DocumentChunk.content_hash == content_hash)
                .limit(1)
            )
            existing = result.first() is not None

            if existing:
                skipped += 1
                continue

            document_chunk = DocumentChunk(
                content=chunk.page_content,
                chunk_metadata=chunk.metadata,
                content_hash=content_hash,
                embedding=embedding,
            )

            self.session.add(document_chunk)
            inserted += 1

        await self.session.commit()
        print(f"Inserted: {inserted}, Skipped: {skipped}")

        return inserted

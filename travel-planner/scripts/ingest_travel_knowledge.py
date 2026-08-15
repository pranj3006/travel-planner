import asyncio

from app.db.session import SessionLocal
from app.rag.ingestion import RAGIngestionPipeline
from app.rag.vectorstores.pgvector_store import PGVectorStore
from sqlalchemy import text


async def main():
    async with SessionLocal() as session:
        result = await session.execute(text("""
                SELECT
                    current_database(),
                    current_schema(),
                    inet_server_addr(),
                    inet_server_port()
                """))

        print("Database info:", result.one())
        vector_store = PGVectorStore(session)

        pipeline = RAGIngestionPipeline(
            vector_store=vector_store,
        )

        result = await pipeline.run()

        print(
            f"Loaded {result['documents']} documents " f"and {result['chunks']} chunks."
        )


if __name__ == "__main__":

    asyncio.run(main())

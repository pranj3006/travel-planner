import asyncio

from app.db.session import SessionLocal
from app.rag.async_retriever import AsyncRetriever
from app.rag.embeddings import Embeddings


async def main():
    async with SessionLocal() as session:

        doc_embd = Embeddings()

        retriever = AsyncRetriever(
            session=session,
            embedding_model=doc_embd.model,
            top_k=5,
        )

        query = "best places to visit in Paris"

        documents = await retriever.ainvoke(query)

        print(f"\nQuery: {query}")
        print(f"Retrieved documents: {len(documents)}")

        for index, document in enumerate(documents, start=1):
            print("\n" + "=" * 60)
            print(f"Result #{index}")
            print("=" * 60)

            print("Content:")
            print(document.page_content)

            print("\nMetadata:")
            print(document.metadata)


if __name__ == "__main__":
    asyncio.run(main())

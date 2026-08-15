import asyncio

from app.db.session import SessionLocal
from app.rag.embeddings import Embeddings
from app.rag.travel_retriever import TravelRetriever


async def main():
    async with SessionLocal() as session:
        doc_embd = Embeddings()
        retriever = TravelRetriever(session=session, embedding_model=doc_embd.model)
        results = await retriever.retrieve(
            "What neighborhoods should I visit in Paris?",
            top_k=3,
        )
        for result in results:
            print("SOURCE:", result.metadata)
            print("CONTENT:", result.content)
            print("---")


if __name__ == "__main__":

    asyncio.run(main())

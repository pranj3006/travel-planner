import asyncio
import json
from pathlib import Path

from app.db.session import SessionLocal
from app.rag.async_retriever import AsyncRetriever
from app.rag.embeddings import Embeddings

DATASET_PATH = Path("data/evaluation/retrieval_dataset.json")


def load_dataset() -> list[dict]:
    with DATASET_PATH.open("r", encoding="utf-8") as file:
        return json.load(file)


def calculate_precision_at_k(
    retrieved_sources: list[str],
    relevant_sources: set[str],
) -> float:

    if not retrieved_sources:
        return 0.0

    relevant_count = sum(
        1 for source in retrieved_sources if source in relevant_sources
    )

    return relevant_count / len(retrieved_sources)


def calculate_recall_at_k(
    retrieved_sources: list[str],
    relevant_sources: set[str],
) -> float:

    if not relevant_sources:
        return 0.0

    retrieved_relevant = sum(
        1 for source in relevant_sources if source in retrieved_sources
    )

    return retrieved_relevant / len(relevant_sources)


async def evaluate():
    dataset = load_dataset()

    top_k = 5
    doc_embd = Embeddings()

    async with SessionLocal() as session:
        retriever = AsyncRetriever(
            session=session,
            embedding_model=doc_embd.model,
            top_k=top_k,
        )

        precision_scores = []
        recall_scores = []

        for test_case in dataset:

            query = test_case["query"]

            expected_sources = set(test_case["relevant_sources"])

            documents = await retriever.ainvoke(query)
            retrieved_sources = []
            for document in documents:
                if document.metadata.get("source"):
                    retrieved_sources.append(document.metadata.get("source"))
                    print(document.chunk_metadata)

            # retrieved_sources = [
            #     document.metadata.get("source")
            #     for document in documents
            #     if document.metadata.get("source")
            # ]

            precision = calculate_precision_at_k(
                retrieved_sources,
                expected_sources,
            )

            recall = calculate_recall_at_k(
                retrieved_sources,
                expected_sources,
            )

            precision_scores.append(precision)
            recall_scores.append(recall)

            print("\n" + "=" * 70)
            print(f"Test: {test_case['id']}")
            print(f"Query: {query}")

            print("\nExpected:")
            print(expected_sources)

            print("\nRetrieved:")
            for source in retrieved_sources:
                print(f"  - {source}")

            print(f"\nPrecision@{top_k}: {precision:.2f}")
            print(f"Recall@{top_k}:    {recall:.2f}")

    avg_precision = (
        sum(precision_scores) / len(precision_scores) if precision_scores else 0.0
    )

    avg_recall = sum(recall_scores) / len(recall_scores) if recall_scores else 0.0

    print("\n" + "=" * 70)
    print("OVERALL RESULTS")
    print("=" * 70)

    print(f"Queries evaluated: {len(dataset)}")
    print(f"Average Precision@{top_k}: {avg_precision:.2f}")
    print(f"Average Recall@{top_k}:    {avg_recall:.2f}")


if __name__ == "__main__":
    asyncio.run(evaluate())

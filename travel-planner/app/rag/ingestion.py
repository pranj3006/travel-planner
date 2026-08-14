from app.rag.chunkers import Chunkers
from app.rag.embeddings import Embeddings
from app.rag.loaders import Loaders
from app.rag.vectorstores.pgvector_store import PGVectorStore


class RAGIngestionPipeline:
    """Ingest travel knowledge into the vector store."""

    def __init__(
        self,
        vector_store: PGVectorStore,
    ):
        self.loaders = Loaders()
        self.chunkers = Chunkers()
        self.embeddings = Embeddings()
        self.vector_store = vector_store

    async def run(self):
        """Load, chunk, embed and persist travel documents."""

        documents = self.loaders.load_travel_documents()

        chunks = self.chunkers.chunk_documents(documents)

        embeddings = self.embeddings.generate_embeddings(chunks)

        await self.vector_store.add_documents(
            chunks,
            embeddings,
        )

        return {
            "documents": len(documents),
            "chunks": len(chunks),
        }

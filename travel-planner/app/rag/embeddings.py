from langchain_huggingface import HuggingFaceEmbeddings


class Embeddings:
    """Embeddings service using HuggingFace models."""

    def __init__(self):
        self.model_name = "sentence-transformers/all-MiniLM-L6-v2"
        self.dimension = 384
        self.model = self.create_embedding_model()

    def create_embedding_model(self):
        return HuggingFaceEmbeddings(model_name=self.model_name)

    def generate_embeddings(self, chunks):
        """Generate embeddings for the given text."""
        vectors = self.model.embed_documents([chunk.page_content for chunk in chunks])
        return vectors

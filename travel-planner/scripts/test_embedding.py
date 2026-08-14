from app.rag.chunkers import Chunkers
from app.rag.embeddings import Embeddings
from app.rag.loaders import Loaders

doc_loader = Loaders()

docs = doc_loader.load_travel_documents()

doc_chunker = Chunkers()
doc_chunks = doc_chunker.chunk_documents(docs)

doc_embd = Embeddings()
doc_vectors = doc_embd.generate_embeddings(doc_chunks)
print(doc_vectors)

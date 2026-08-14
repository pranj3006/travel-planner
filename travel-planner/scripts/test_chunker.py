from app.rag.chunkers import Chunkers
from app.rag.loaders import Loaders

doc_loader = Loaders()

docs = doc_loader.load_travel_documents()

doc_chunker = Chunkers()
doc_chunks = doc_chunker.chunk_documents(docs)
print(doc_chunks)

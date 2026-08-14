from app.rag.loaders import Loaders

doc_loader = Loaders()

result = doc_loader.load_travel_documents()

print(result)

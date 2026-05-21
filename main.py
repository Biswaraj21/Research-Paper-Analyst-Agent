from embeddings.embedder import Embedder
from vectorstore.faiss_store import FAISSStore
from retrieval.retriever import Retriever
import os

embedder = Embedder()

store = FAISSStore(dimension=384)

if not os.path.exists("outputs/faiss.index"):
    print('Run build_index.py first')
    exit(1)

store.load(
    "outputs/faiss.index",
    "outputs/documents.pkl"
)
print("Index loaded successfully")
retriever = Retriever(
    embedder,
    store
)

while True:
    query = input("\nEnter query: ")
    if query.lower() == "exit":
        break
    results = retriever.retrieve(query)
    for i, result in enumerate(results):
        print(f"\nRESULT {i+1}")
        print("SOURCE:", result["source"])
        print(result["text"][:500])
from ingestion.pdf_loader import PDFLoader
from ingestion.chunker import DocumentChunker
from embeddings.embedder import Embedder
from vectorstore.faiss_store import FAISSStore

loader = PDFLoader("data/papers")
documents = loader.load_pdfs()

chunker = DocumentChunker()
chunks = chunker.chunk_documents(documents)

embedder = Embedder()
embeddings = embedder.embed_documents(chunks)

dimension = len(embeddings[0])
store = FAISSStore(dimension)
store.add_documents(
    chunks,
    embeddings
)

store.save(
    "outputs/faiss.index",
    "outputs/documents.pkl"
)
print("Index built and saved.")
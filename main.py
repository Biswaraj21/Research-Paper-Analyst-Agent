from ingestion.pdf_loader import PDFLoader
from ingestion.chunker import DocumentChunker
from ingestion.save_chunks import save_chunks

loader = PDFLoader("data/papers")
documents = loader.load_pdfs()

chunker = DocumentChunker()
chunks = chunker.chunk_documents(documents)
# print(f"Loaded {len(documents)} PDFs")
# print(documents[0]["text"][:1000])
# print(f"Split {len(chunks)} chunks")
# print(f"First chunk: {chunks[0]}")

save_chunks(chunks, 'outputs/chunks.json')
from sentence_transformers import SentenceTransformer

class Embedder:
    def __init__(self,model_name='all-MiniLM-L6-v2'):
        try:
            self.model = SentenceTransformer(model_name)
            print(f"Loaded model: {model_name}")
        except Exception as e:
            print(f"Error loading model: {e}")
            raise

    def embed_text(self,text):
        return self.model.encode(text)

    def embed_documents(self,documents):
        texts=[
            doc['text'] for doc in documents
        ]
        embeddings =self.model.encode(
            texts,
            show_progress_bar=True
        )
        return embeddings
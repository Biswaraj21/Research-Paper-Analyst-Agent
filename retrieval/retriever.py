class Retriever:
    def __init__(self,embedder,vectorstore):
        self.vectorstore=vectorstore
        self.embedder=embedder
    
    def retrieve(self,query,k=5):
        query_emb=self.embedder.embed_text(query)
        return self.vectorstore.search(query_emb,k)
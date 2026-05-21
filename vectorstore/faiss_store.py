import faiss
import numpy as np
import pickle

class FAISSStore:
    def __init__(self,dimension):
        self.dimension = dimension
        self.index = faiss.IndexFlatL2(dimension)
        self.documents=[]

    def add_embeddings(self,documents,embeddings):
        embeddings=np.array(embeddings,dtype='float32')
        self.index.add(embeddings)
        self.documents.extend(documents)

    def search(self,query_embedding,k=5):
        query=np.array([query_embedding],dtype='float32')
        distances,indices=self.index.search(query,k)
        results=[]
        for idx in indices[0]:
            results.append(self.documents[idx])
        return results

    def save(self,index_path,doc_path):
        faiss.write_index(self.index,index_path)
        with open(doc_path,'wb') as f:
            pickle.dump(self.documents,f)

    def load(self,index_path,doc_path):
        self.index=faiss.read_index(index_path)
        with open(doc_path,'rb') as f:
            self.documents=pickle.load(f)
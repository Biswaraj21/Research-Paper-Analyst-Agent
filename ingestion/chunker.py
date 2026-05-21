from langchain_text_splitters import RecursiveCharacterTextSplitter

class DocumentChunker:
    def __init__(self, chunk_size=500, chunk_overlap=100):
        self.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap
        )
    def chunk_documents(self, documents):
        chunk_doc=[]
        for doc in documents:
            chunks=self.text_splitter.split_text(doc['text'])
            for i,chunk in enumerate(chunks):
                chunk_doc.append({
                    'chunk_id':i,
                    'source':doc['filename'],
                    'text':chunk,
                    'char_count':len(chunk),
                    'word_count':len(chunk.split())
                })
        return chunk_doc
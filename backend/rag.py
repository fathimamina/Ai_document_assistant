import fitz
import numpy as np
import faiss
from sentence_transformers import SentenceTransformer

model = SentenceTransformer('all-MiniLM-L6-v2')

class RAG:
    def __init__(self):
        self.index = None 
        self.chunks = []

    # PDF Loader
    def load_pdf(self,file_path):

        doc = fitz.open(file_path)
        text = ""

        for page in doc:
            text += page.get_text()

        return text 

    #Chunking
    def chunk_text(self, text, chunk_size=500, overlap=100):

        chunks = []
        start = 0

        while start < len(text):

            end = start + chunk_size
            chunks.append(text[start:end])

            start = end - overlap

        return chunks
    
    # Build Vector DB
    def build_index(self, chunks):

        self.chunks = chunks

        embeddings = model.encode(chunks)
        embeddings = np.array(embeddings).astype("float32")

        dim = embeddings.shape[1]

        self.index = faiss.IndexFlatL2(dim)
        self.index.add(embeddings)

    #Search
    def search(self, query, k=3):

        q_emb = model.encode([query])
        q_emb = np.array(q_emb).astype("float32")

        distances, indices = self.index.search(q_emb, k)

        return [self.chunks[i] for i in indices[0]]
    
    #Pipeline
    def process_pdf(self, file_path):

        text = self.load_pdf(file_path)
        chunks = self.chunk_text(text)
        self.build_index(chunks)
# rag/retriever.py
import faiss
import numpy as np
import pickle
from sentence_transformers import SentenceTransformer

class InventoryRetriever:
    def __init__(self):
        # Load saved index and documents
        self.index = faiss.read_index('rag/inventory.index')
        with open('rag/documents.pkl', 'rb') as f:
            self.documents = pickle.load(f)
        self.model = SentenceTransformer('all-MiniLM-L6-v2')

    def retrieve(self, query: str, top_k: int = 3) -> list:
        # Convert query to vector
        query_vec = self.model.encode([query]).astype('float32')
        # Search FAISS index
        distances, indices = self.index.search(query_vec, top_k)
        # Return matching documents
        results = []
        for idx in indices[0]:
            if idx != -1:
                results.append(self.documents[idx])
        return results

# Quick test
if __name__ == '__main__':
    retriever = InventoryRetriever()
    results = retriever.retrieve('wireless headphones')
    for r in results:
        print(r)
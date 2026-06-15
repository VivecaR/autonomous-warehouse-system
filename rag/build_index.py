import pandas as pd
import faiss
import numpy as np
import pickle
from sentence_transformers import SentenceTransformer

def build_inventory_index():
    # 1. Load the dataset
    df = pd.read_csv('data/inventory.csv', comment='#')
  
    print(df.columns)
    print(df.head())
    # 2. Convert each row to a descriptive sentence
    documents = []

    for _, row in df.iterrows():
        text = (
            f"Item ID: {row['item_id']} | Name: {row['name']} | "
            f"Category: {row['category']} | Location: {row['location']} | "
            f"Quantity: {row['quantity']} | Status: {row['status']}"
        )
        documents.append(text)

    # 3. Load embedding model
    print("Loading embedding model...")
    model = SentenceTransformer('all-MiniLM-L6-v2')

    # 4. Generate embeddings
    print("Generating embeddings...")
    embeddings = model.encode(documents, show_progress_bar=True)
    embeddings = np.array(embeddings).astype('float32')

    # 5. Build FAISS index
    dimension = embeddings.shape[1]
    index = faiss.IndexFlatL2(dimension)
    index.add(embeddings)

    # 6. Save index
    faiss.write_index(index, 'rag/inventory.index')

    with open('rag/documents.pkl', 'wb') as f:
        pickle.dump(documents, f)

    print(f"Index built with {len(documents)} items!")

if __name__ == '__main__':
    build_inventory_index()
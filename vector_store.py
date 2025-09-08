import faiss
import numpy as np
import pickle
import os

index_file = "data/faiss_index.pkl"

def create_index(embeddings):
    dim = embeddings.shape[1]
    index = faiss.IndexFlatL2(dim)
    index.add(embeddings)
    return index

def save_index(index):
    faiss.write_index(index, "data/faiss.index")

def load_index():
    if os.path.exists("data/faiss.index"):
        return faiss.read_index("data/faiss.index")
    return None

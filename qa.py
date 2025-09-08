from embeddings import get_embeddings
from vector_store import load_index
import numpy as np

def retrieve(query, chunks, top_k=3):
    index = load_index()
    if index is None:
        return []
    query_emb = get_embeddings([query])
    D, I = index.search(query_emb, top_k)
    results = []
    for idx in I[0]:
        results.append(chunks[idx])
    return results

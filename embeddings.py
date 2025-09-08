from sentence_transformers import SentenceTransformer
import numpy as np

model = SentenceTransformer('all-MiniLM-L6-v2')  # or load another model

def get_embeddings(chunks):
    embeddings = model.encode(chunks, convert_to_tensor=False)
    return np.array(embeddings)

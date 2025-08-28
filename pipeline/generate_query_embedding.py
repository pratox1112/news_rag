from sentence_transformers import SentenceTransformer
import numpy as np


def generate_query_embedding(chunk_embeddings, method, query_text="Key highlights of the news articles"):
    """
    Generate a vector representing what you want to summarize.
    
    method: "generic" -> use a fixed query string
            "mean" -> use the mean embedding of all chunks
    """
    embedding_model = SentenceTransformer('all-MiniLM-L6-v2')
    
    if method == "generic":
        query_embedding = embedding_model.encode(query_text, convert_to_numpy=True).astype("float32").reshape(1, -1)
    elif method == "mean":
        query_embedding = np.mean(chunk_embeddings, axis=0).reshape(1, -1)
    else:
        raise ValueError("method must be 'generic' or 'mean'")

    query_embedding /= np.linalg.norm(query_embedding)

    return query_embedding
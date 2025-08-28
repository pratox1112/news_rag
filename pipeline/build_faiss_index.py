import faiss

def build_faiss_index(embeddings):
    """Build a FAISS vector index from embeddings."""
    dimension = embeddings.shape[1]
    index = faiss.IndexFlatIP(dimension)
    index.add(embeddings)
    return index
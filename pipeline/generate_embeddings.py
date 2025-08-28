import numpy as np

def generate_embeddings(chunks, chunking_model, batch_size = 32):
    texts = [chunk["chunk_text"] for chunk in chunks]

    # Generate embeddings in batches
    embeddings = chunking_model.encode(
        texts,
        batch_size=batch_size,
        convert_to_numpy=True,
        normalize_embeddings=True  # Improves cosine similarity
    )

    # Convert to float32 for lower memory usage
    return embeddings.astype("float32")
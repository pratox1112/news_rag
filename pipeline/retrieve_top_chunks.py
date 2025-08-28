import numpy as np
from rank_bm25 import BM25Okapi
from nltk.tokenize import word_tokenize

def hybrid_dynamic_top_chunks(
    query_vector,
    article_chunks,
    faiss_index,
    bm25_index,
    tokenized_query,
    top_k=20,
    similarity_threshold=0.5,
    alpha=0.5
):
    """
    Hybrid retrieval combining BM25 and dense similarity with dynamic filtering.
    """
    # Step 1: Get BM25 scores and top indices
    bm25_scores = bm25_index.get_scores(word_tokenize("Provide a summary of the articles for the reader to understand the news".lower()))
    bm25_top_idx = np.argsort(bm25_scores)[::-1][:top_k]

    # Step 2: FAISS search (dense semantic)
    D, dense_top_idx = faiss_index.search(query_vector.reshape(1, -1), top_k)
    dense_top_idx = dense_top_idx[0]
    
    # Step 3: Filter dense results by cosine similarity threshold
    valid_dense = []
    for score, idx in zip(D[0], dense_top_idx):
        if idx >= len(article_chunks):
            continue
        cosine_sim = 1 - score / 2
        if cosine_sim >= similarity_threshold:
            valid_dense.append((idx, cosine_sim))

    # Step 4: Combine BM25 and dense similarity
    combined_scores = {}

    # Add BM25 scores (weighted)
    for idx in bm25_top_idx:
        combined_scores[idx] = (1 - alpha) * bm25_scores[idx]

    # Add dense scores (weighted)
    for idx, sim in valid_dense:
        combined_scores[idx] = combined_scores.get(idx, 0) + alpha * sim

    # Step 5: Sort and return top chunks
    final_top_idx = sorted(combined_scores, key=combined_scores.get, reverse=True)[:top_k]
    return [article_chunks[idx] for idx in final_top_idx]

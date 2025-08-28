from typing import List
from sentence_transformers import SentenceTransformer
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity
import re

def map_summary_sentences_to_articles(summary: str, article_chunks: List[dict], embedding_model) -> List[dict]:
    """
    For each sentence in the summary, find the most relevant article (title only) based on semantic similarity.

    Args:
        summary (str): The generated summary.
        article_chunks (List[dict]): List of chunks with 'article_title' and 'chunk_text'.
        embedding_model: A sentence transformer model for embedding generation.

    Returns:
        List[dict]: A list where each item maps a summary sentence to its most relevant article.
    """
    # 1. Split the summary into sentences
    sentences = re.split(r'(?<=[.!?]) +', summary.strip())
    
    # 2. Generate embeddings for each sentence
    sentence_embeddings = embedding_model.encode(sentences, convert_to_numpy=True)
    
    # 3. Get chunk embeddings and corresponding article titles
    chunk_texts = [chunk["chunk_text"] for chunk in article_chunks]
    chunk_titles = [chunk["article_title"] for chunk in article_chunks]
    chunk_embeddings = embedding_model.encode(chunk_texts, convert_to_numpy=True)

    # 4. Map each sentence to the most similar article title
    sentence_article_map = []
    for idx, sentence_emb in enumerate(sentence_embeddings):
        similarities = cosine_similarity([sentence_emb], chunk_embeddings)[0]
        best_match_index = np.argmax(similarities)
        best_article_title = chunk_titles[best_match_index]

        sentence_article_map.append({
            "sentence": sentences[idx],
            "article_title": best_article_title
        })

    return sentence_article_map

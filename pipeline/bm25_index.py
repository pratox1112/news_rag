from nltk.tokenize import word_tokenize
from rank_bm25 import BM25Okapi

def build_bm25_index(article_chunks):
    # Step 1: Extract all chunk texts
    texts = [chunk["chunk_text"] for chunk in article_chunks]

    # Step 2: Tokenize and lowercase each one
    tokenized_texts = [word_tokenize(text.lower()) for text in texts]

    bm25 = BM25Okapi(tokenized_texts)

    return bm25


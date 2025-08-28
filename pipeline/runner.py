# pipeline/runner.py

from pipeline.fetch import fetch_articles
from pipeline.chunk import chunk_articles
from pipeline.generate_embeddings import generate_embeddings
from pipeline.build_faiss_index import build_faiss_index
from pipeline.bm25_index import build_bm25_index
from pipeline.generate_query_embedding import generate_query_embedding
from pipeline.generate_query_token import generate_query_token
from pipeline.retrieve_top_chunks import hybrid_dynamic_top_chunks
from pipeline.summarize_chunks import summarize_chunks
from pipeline.map_sentence import map_summary_sentences_to_articles

from sentence_transformers import SentenceTransformer
import time


def run_pipeline(category_id: str, category_name: str, summary_style: str, client):
    timings = {}

    # 1. Fetch news
    start = time.time()
    articles = fetch_articles(category_id)
    timings["fetch"] = time.time() - start

    # 2. Chunk articles
    start = time.time()
    chunks = chunk_articles(articles)
    timings["chunk"] = time.time() - start

    # 3. Embedding
    start = time.time()
    chunk_model = SentenceTransformer('BAAI/bge-small-en')
    chunk_embeddings = generate_embeddings(chunks, chunk_model)
    timings["embedding"] = time.time() - start

    # 4. Indexing
    start = time.time()
    faiss_index = build_faiss_index(chunk_embeddings)
    bm25_index = build_bm25_index(chunks)
    timings["indexing"] = time.time() - start

    # 5. Query embedding + token
    start = time.time()
    query_emb = generate_query_embedding(chunk_embeddings, method="generic")
    tokenized_query = generate_query_token()
    timings["query"] = time.time() - start

    # 6. Retrieval
    start = time.time()
    top_chunks = hybrid_dynamic_top_chunks(query_emb, chunks, faiss_index, bm25_index, tokenized_query)
    timings["retrieval"] = time.time() - start

    # 7. Summarization
    start = time.time()
    summary = summarize_chunks(top_chunks, summary_style)
    timings["summarization"] = time.time() - start


    # 9. Sentence-to-article mapping
    start = time.time()
    mapping_model = SentenceTransformer('all-MiniLM-L6-v2')
    sentence_map = map_summary_sentences_to_articles(summary, chunks, mapping_model)
    timings["mapping"] = time.time() - start

    return {
        "summary": summary,
        "sentence_map": sentence_map,
        "timings": timings
    }

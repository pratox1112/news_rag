project:
  name: RAG-Based News Summarizer
  description: >
    An intelligent news summarization pipeline powered by Retrieval-Augmented Generation (RAG),
    dense and sparse search, and LLM-based summarization and fact-checking. Users can choose a
    news category and summarization style to get quick, trustworthy summaries of the latest headlines.

features:
  - Fetches real-time news from The Guardian API
  - Retrieves top relevant content using hybrid search (FAISS + BM25)
  - Chunks and embeds articles using Sentence Transformers
  - Summarizes content using Groq's LLaMA-3 models
  - Fact-checks each sentence of the summary against the source articles
  - Maps each summary sentence back to the most relevant article
  - Streamlit interface for interactive exploration

tech_stack:
  News Source: "The Guardian API"
  Embeddings: "SentenceTransformers (bge, MiniLM)"
  Dense Search: "FAISS"
  Sparse Search: "BM25 (rank_bm25)"
  Retrieval Method: "Hybrid (BM25 + FAISS)"
  Summarization: "Groq LLaMA-3"
  UI: "Streamlit"
  Secrets Handling: ".env + python-dotenv"

folder_structure: |
  news_summarizer/
  ├── pipeline/
  │   ├── fetch.py
  │   ├── chunk.py
  │   ├── generate_embeddings.py
  │   ├── build_faiss_index.py
  │   ├── bm25_index.py
  │   ├── generate_query_embedding.py
  │   ├── generate_query_token.py
  │   ├── retrieve_top_chunks.py
  │   ├── summarize_chunks.py
  │   ├── map_sentence.py
  │   └── runner.py
  ├── config/
  │   └── config.py
  ├── streamlit_app/
  │   └── app.py
  ├── main.py
  ├── requirements.txt
  └── .env

how_to_run:
  steps:
    - step: Clone the repository
      commands:
        - git clone https://github.com/<your-username>/news_summarizer.git
        - cd news_summarizer
    - step: Create and activate virtual environment
      windows: |
        python -m venv venv
        venv\Scripts\activate
      linux_mac: |
        python -m venv venv
        source venv/bin/activate
    - step: Install dependencies
      commands:
        - pip install -r requirements.txt
    - step: Create .env file
      example:
        GROQ_API_KEY: your_actual_groq_key
        GUARDIAN_API_KEY: your_guardian_api_key
    - step: Run Streamlit app
      command: streamlit run streamlit_app/app.py

summary_styles:
  - bullet: Numbered concise bullet points
  - tldr: One-paragraph high-level summary
  - narrative: Three-paragraph human-style story summary

example_output:
  - Summary of top articles
  - Fact-checking report
  - Sentence-to-article mapping

security:
  note: >
    This repo uses .env files for secret management. Make sure you never commit your API keys.
    The .env file is already included in .gitignore.

future_improvements:
  - Multi-language support
  - Custom user queries
  - Save summaries for later
  - Summarization via other LLMs (Claude, GPT-4)

license:
  type: MIT
  note: Feel free to fork, modify, and use.

author:
  name: Pratosh Karthikeyan
  github: https://github.com/pratox1112

# 📰 RAG-Based News Summarizer

An intelligent news summarization pipeline powered by **Retrieval-Augmented Generation (RAG)**.  
It combines **dense and sparse search** with **LLM-based summarization and fact-checking**.

Users can choose a news category and a preferred summary style to get quick, trustworthy summaries of the latest headlines.

---

## ✨ Features

- 🔎 Fetches real-time news from **The Guardian API**
- 🧠 Retrieves top relevant content using **hybrid search** (FAISS + BM25)
- 🧩 Chunks and embeds articles using **Sentence Transformers**
- 📝 Summarizes content using **Groq's LLaMA-3** models
- ✅ **Fact-checks** each sentence of the summary against the source articles
- 🔗 Maps each summary sentence to the **most relevant article**
- 💡 Clean, interactive **Streamlit interface**

---

## 🧱 Tech Stack

| Component         | Tool / Library                        |
|------------------|----------------------------------------|
| News Source      | The Guardian API                       |
| Embeddings       | SentenceTransformers (`bge`, `MiniLM`) |
| Dense Search     | FAISS                                  |
| Sparse Search    | BM25 (`rank_bm25`)                     |
| Retrieval Method | Hybrid (BM25 + FAISS)                  |
| Summarization    | Groq LLaMA-3                           |
| UI               | Streamlit                              |
| Secrets Handling | `.env` + `python-dotenv`               |

---

## 🗂️ Folder Structure

```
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
```

---

## 🚀 How to Run

### 1. Clone the Repository

```bash
git clone https://github.com/<your-username>/news_summarizer.git
cd news_summarizer
```

### 2. Create and Activate Virtual Environment

#### On Windows:
```bash
python -m venv venv
venv\Scripts\activate
```

#### On Mac/Linux:
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Create `.env` File

Create a `.env` file in the root directory:

```env
GROQ_API_KEY=your_groq_api_key
GUARDIAN_API_KEY=your_guardian_api_key
```

### 5. Run the App

```bash
streamlit run streamlit_app/app.py
```

---

## ✍️ Summary Styles Supported

- `bullet`: Numbered bullet-point summary  
- `tldr`: One-paragraph overview  
- `narrative`: Three-paragraph human-like story  

---

## 📌 Output Includes

- ✅ Summarized news based on your chosen category and style  
- 🧠 Sentence-level fact-checking report  
- 🔗 Mapping of each summary sentence to the source article title  

---

## 🔐 Security Notice

This project uses `.env` files for API key management.  
**Never commit your `.env` file or hardcoded API keys to GitHub** — it is excluded in `.gitignore`.

---

## 💡 Future Improvements

- Add support for multilingual news sources  
- Allow free-text query search  
- Improve summarization accuracy with ensemble models  
- Add persistent storage of summary results  

---

## 📜 License

This project is licensed under the **MIT License**.

---

## 👤 Author

**Pratosh Karthikeyan**  
GitHub: [@pratox1112](https://github.com/pratox1112)

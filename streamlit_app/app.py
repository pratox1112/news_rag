import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
# streamlit_app/app.py
import streamlit as st
from groq import Groq

from config.config import GROQ_API_KEY
from pipeline.runner import run_pipeline

CATEGORIES = {
    "World News": "world",
    "UK News": "uk-news",
    "US News": "us-news",
    "Politics": "politics",
    "Business": "business",
    "Technology": "technology",
    "Science": "science",
    "Environment": "environment",
    "Sport": "sport",
    "Culture & Arts": "culture"
}

# Page setup
st.set_page_config(page_title="RAG News Summarizer", layout="wide")
st.title("🗞️ RAG-Based News Summarizer")
st.caption("Summarize recent news by category using Groq, FAISS, and BM25")

# Initialize session state
if 'selected_category' not in st.session_state:
    st.session_state.selected_category = "World"
if 'selected_style' not in st.session_state:
    st.session_state.selected_style = "bullet"

# Category Selection Buttons
st.subheader("📰 Choose News Category")
cols = st.columns(5)  # 5 columns for 10 categories (2 rows)

category_list = list(CATEGORIES.keys())
for i, category in enumerate(category_list):
    col = cols[i % 5]
    with col:
        if st.button(category, key=f"cat_{category}", use_container_width=True):
            st.session_state.selected_category = category

# Show selected category
st.info(f"Selected Category: **{st.session_state.selected_category}**")

# Style Selection Buttons
st.subheader("📝 Choose Summary Style")
style_cols = st.columns(3)

styles = ["bullet", "tldr", "narrative"]
for i, style in enumerate(styles):
    with style_cols[i]:
        if st.button(style.upper(), key=f"style_{style}", use_container_width=True):
            st.session_state.selected_style = style

# Show selected style
st.info(f"Selected Style: **{st.session_state.selected_style}**")

# Run Button
st.markdown("---")
if st.button("🚀 Run Summarizer", type="primary", use_container_width=True):
    st.session_state.run = True

# Sidebar (now minimal)
with st.sidebar:
    st.header("ℹ️ Selected Choices")
    st.write(f"**Category:** {st.session_state.selected_category}")
    st.write(f"**Style:** {st.session_state.selected_style}")

# Run pipeline
if st.session_state.get("run"):
    try:
        selected_category_id = CATEGORIES[st.session_state.selected_category]
        client = Groq(api_key=GROQ_API_KEY)
        
        with st.spinner("🔄 Processing news..."):
            output = run_pipeline(selected_category_id, st.session_state.selected_category, st.session_state.selected_style, client)

        st.subheader("📄 Summary")
        st.write(output["summary"])

        st.subheader("📌 Sentence-to-Article Mapping ")
        
        for item in output["sentence_map"]:
            st.markdown(f"- **{item['sentence']}** → {item['article_title']}")

        with st.expander("⏱️ Timings"):
            for k, v in output["timings"].items():
                st.write(f"{k}: {v:.2f} sec")

        # Reset the run states
        st.session_state.run = False

    except Exception as e:
        st.error(f"Something went wrong: {e}")
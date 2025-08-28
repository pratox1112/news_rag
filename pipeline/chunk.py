from langchain.text_splitter import RecursiveCharacterTextSplitter

def chunk_articles(articles, chunk_size=200, chunk_overlap=20):
    """Split each article into chunks with titles included."""
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap
    )
    article_chunks = []
    for article in articles:
        text_with_title = f"Title: {article['title']}\n{article['text']}"
        chunks = splitter.split_text(text_with_title)
        for chunk in chunks:
            article_chunks.append({
                "article_title": article["title"],
                "chunk_text": chunk
            })
    return article_chunks

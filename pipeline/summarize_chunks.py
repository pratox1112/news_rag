from groq import Groq
from config.config import GROQ_API_KEY

def summarize_chunks(top_chunks, style):
    """
    Summarize the retrieved chunks using Groq in different styles.
    Styles: 'bullet', 'tldr', 'narrative'
    """
    context = "\n\n".join([f"{c['article_title']}:\n{c['chunk_text']}" for c in top_chunks])

    if style == "bullet":
        prompt = f"Summarize the following news articles into concise bullet points that are easy to read. Number the bullet points:\n\n{context}"
    elif style == "tldr":
        prompt = f"Provide a TL;DR summary of the following news articles. Just the key points in a short paragraph:\n\n{context}"
    elif style == "narrative":
        prompt = f"Summarize the following news into 3 short paragraphs in a simple, narrative style for readers to easily understand:\n\n{context}"
    else:
        raise ValueError("Invalid summarization style. Choose from 'bullet', 'tldr', or 'narrative'.")

    client = Groq(api_key=GROQ_API_KEY)

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",  # or your preferred Groq model
        messages=[{"role": "user", "content": prompt}],
        temperature=0.3,
        max_tokens=1000
    )

    summary_text = response.choices[0].message.content

    return summary_text 


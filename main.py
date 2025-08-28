# main.py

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

def choose_category():
    print("📚 Choose a category to build your RAG pipeline:")
    for i, name in enumerate(CATEGORIES.keys(), 1):
        print(f"{i}. {name}")
    choice = int(input("Enter a number (1-10): "))
    return list(CATEGORIES.items())[choice - 1]

def choose_style():
    print("\n📝 Choose a summarization style:")
    print("1. Bullet Points")
    print("2. TL;DR")
    print("3. Narrative")
    style_map = {1: "bullet", 2: "tldr", 3: "narrative"}
    style_choice = int(input("Enter a number (1-3): "))
    return style_map[style_choice]

if __name__ == "__main__":
    category_name, category_id = choose_category()
    summary_style = choose_style()

    print(f"\n🗞️ Running pipeline for {category_name} in '{summary_style}' style...\n")
    client = Groq(api_key=GROQ_API_KEY)

    output = run_pipeline(category_id, category_name, summary_style, client)

    print("\n📄 Summary:\n")
    print(output["summary"])

    print("\n📌 Sentence-to-Article Mapping\n")
    for item in output["sentence_map"]:
        print(f"- **{item['sentence']}** → {item['article_title']}")

    print("\n⏱️ Timings:")
    for step, duration in output["timings"].items():
        print(f"- {step}: {duration:.2f} sec")

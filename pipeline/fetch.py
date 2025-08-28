import requests
from datetime import datetime, timedelta
from config.config import GUARDIAN_API_KEY

def fetch_articles(category_id, days_back=1, page_size=50):
    """Fetch articles from Guardian API for a given category and past week."""
    from_date = (datetime.now() - timedelta(days=days_back)).strftime("%Y-%m-%d")
    url = "https://content.guardianapis.com/search"
    params = {
        "section": category_id,
        "from-date": from_date,
        "order-by": "newest",
        "page-size": page_size,
        "show-fields": "bodyText",
        "api-key": GUARDIAN_API_KEY
    }
    response = requests.get(url, params=params)
    if response.status_code != 200:
        raise Exception(f"Error fetching articles: {response.status_code} {response.text}")
    results = response.json().get("response", {}).get("results", [])
    articles = [{"title": a["webTitle"], "text": a.get("fields", {}).get("bodyText", "")} for a in results]
    return articles
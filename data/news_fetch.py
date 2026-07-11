import requests
import json
import os
from pathlib import Path
from dotenv import load_dotenv

# Load .env from project root
ROOT_DIR = Path(__file__).resolve().parent.parent
load_dotenv(ROOT_DIR / ".env")

API_KEY = os.getenv("NEWS_API_KEY")

if not API_KEY:
    raise ValueError("NEWS_API_KEY not found in .env file")

URL = (
    "https://newsapi.org/v2/everything?"
    f"q=finance OR stock OR economy&"
    "language=en&"
    "sortBy=publishedAt&"
    "pageSize=20&"
    f"apiKey={API_KEY}"
)

BASE_DIR = Path(__file__).resolve().parent
OUTPUT_FILE = BASE_DIR / "financial_news.json"


def fetch_news():
    response = requests.get(URL)

    if response.status_code != 200:
        print("Error:", response.status_code)
        return []

    data = response.json()

    articles = []

    for article in data.get("articles", []):
        articles.append({
            "title": article.get("title"),
            "description": article.get("description"),
            "content": article.get("content"),
            "source": article.get("source", {}).get("name"),
            "published_at": article.get("publishedAt"),
            "url": article.get("url")
        })

    return articles


def save_news(news):
    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        json.dump(news, file, indent=4)


if __name__ == "__main__":
    news = fetch_news()
    save_news(news)

    print(f"{len(news)} articles saved successfully.")
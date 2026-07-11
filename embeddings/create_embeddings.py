import json
from pathlib import Path
from sentence_transformers import SentenceTransformer

# Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Get project root
BASE_DIR = Path(__file__).resolve().parent.parent

# Path to cleaned news
DATA_PATH = BASE_DIR / "data" / "cleaned_financial_news.json"

# Output file
OUTPUT_PATH = BASE_DIR / "embeddings" / "embedded_news.json"


def load_news(file_path):
    with open(file_path, "r", encoding="utf-8") as file:
        return json.load(file)


def create_embeddings(news):
    embedded_articles = []

    for article in news:
        text = f"{article['title']} {article['description']}"

        embedding = model.encode(text).tolist()

        embedded_articles.append({
            "title": article["title"],
            "description": article["description"],
            "content": article["content"],
            "source": article["source"],
            "published_at": article["published_at"],
            "url": article["url"],
            "embedding": embedding
        })

    return embedded_articles


def save_embeddings(data, output_file):
    with open(output_file, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)


if __name__ == "__main__":
    news = load_news(DATA_PATH)

    embedded_news = create_embeddings(news)

    save_embeddings(embedded_news, OUTPUT_PATH)

    print(f"Created embeddings for {len(embedded_news)} articles.")
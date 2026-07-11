import os
from pathlib import Path

from dotenv import load_dotenv
from sentence_transformers import SentenceTransformer
from qdrant_client import QdrantClient

# ==========================
# Load Environment Variables
# ==========================

ROOT_DIR = Path(__file__).resolve().parent.parent
load_dotenv(ROOT_DIR / ".env")

QDRANT_URL = os.getenv("QDRANT_URL")
QDRANT_API_KEY = os.getenv("QDRANT_API_KEY")

if not QDRANT_URL or not QDRANT_API_KEY:
    raise ValueError(
        "QDRANT_URL or QDRANT_API_KEY is missing. Check your .env file."
    )

COLLECTION_NAME = "financial_news"

# ==========================
# Connect to Qdrant
# ==========================

client = QdrantClient(
    url=QDRANT_URL,
    api_key=QDRANT_API_KEY,
)

# ==========================
# Load Embedding Model
# ==========================

model = SentenceTransformer("all-MiniLM-L6-v2")

# ==========================
# Search Function
# ==========================

def search_news(query, limit=5):
    query_vector = model.encode(query).tolist()

    results = client.query_points(
        collection_name=COLLECTION_NAME,
        query=query_vector,
        limit=limit,
        with_payload=True,
    )

    return results.points

# ==========================
# Test
# ==========================

if __name__ == "__main__":

    question = input("Ask a financial question: ")

    results = search_news(question)

    print("\nTop Matching Articles:\n")

    for i, item in enumerate(results, start=1):
        print("=" * 60)
        print(f"Result {i}")
        print("=" * 60)
        print("Title:", item.payload["title"])
        print("Description:", item.payload["description"])
        print("Source:", item.payload["source"])
        print("Score:", round(item.score, 4))
        print()
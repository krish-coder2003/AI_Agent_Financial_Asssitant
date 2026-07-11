import json
from pathlib import Path
from qdrant_client import QdrantClient
from qdrant_client.models import Distance, VectorParams, PointStruct

# ==========================
# Qdrant Configuration
# ==========================

import os
from pathlib import Path
from dotenv import load_dotenv

ROOT_DIR = Path(__file__).resolve().parent.parent
load_dotenv(ROOT_DIR / ".env")

QDRANT_URL = os.getenv("QDRANT_URL")
QDRANT_API_KEY = os.getenv("QDRANT_API_KEY")

COLLECTION_NAME = "financial_news"

if not QDRANT_URL or not QDRANT_API_KEY:
    raise ValueError(
        "QDRANT_URL or QDRANT_API_KEY is missing. Check your .env file."
    )

# ==========================
# Connect to Qdrant
# ==========================

client = QdrantClient(
    url=QDRANT_URL,
    api_key=QDRANT_API_KEY,
)

# ==========================
# Load Embeddings
# ==========================

BASE_DIR = Path(__file__).resolve().parent.parent

embedding_file = BASE_DIR / "embeddings" / "embedded_news.json"

with open(embedding_file, "r", encoding="utf-8") as f:
    articles = json.load(f)

# ==========================
# Create Collection
# ==========================

collections = client.get_collections().collections

collection_names = [c.name for c in collections]

if COLLECTION_NAME not in collection_names:
    client.create_collection(
        collection_name=COLLECTION_NAME,
        vectors_config=VectorParams(
            size=384,
            distance=Distance.COSINE,
        ),
    )

print("Collection Ready")

# ==========================
# Upload Articles
# ==========================

points = []

for idx, article in enumerate(articles):

    points.append(
        PointStruct(
            id=idx,

            vector=article["embedding"],

            payload={
                "title": article["title"],
                "description": article["description"],
                "content": article["content"],
                "source": article["source"],
                "published_at": article["published_at"],
                "url": article["url"],
            },
        )
    )

client.upsert(
    collection_name=COLLECTION_NAME,
    points=points,
)

print(f"Uploaded {len(points)} articles.")
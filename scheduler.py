import time
import subprocess

INTERVAL = 30 * 60   # 30 minutes

while True:

    print("=" * 50)
    print("Updating Financial News...")
    print("=" * 50)

    subprocess.run(["python", "data/news_fetch.py"])
    subprocess.run(["python", "data/preprocess.py"])
    subprocess.run(["python", "embeddings/create_embeddings.py"])
    subprocess.run(["python", "vector_db/qdrant_manager.py"])

    print("Update Completed.")
    print("Sleeping for 30 minutes...\n")

    time.sleep(INTERVAL)
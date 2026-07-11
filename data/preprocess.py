import json


def load_news(file_path):
    with open(file_path, "r", encoding="utf-8") as file:
        return json.load(file)


def clean_news(news):
    cleaned_news = []
    seen_titles = set()

    for article in news:
        title = article.get("title", "")
        description = article.get("description", "")
        content = article.get("content", "")

        # Skip if title or description is missing
        if not title or not description:
            continue

        # Remove duplicate titles
        if title in seen_titles:
            continue

        seen_titles.add(title)

        cleaned_news.append({
            "title": title.strip(),
            "description": description.strip(),
            "content": content.strip() if content else "",
            "source": article.get("source", ""),
            "published_at": article.get("published_at", ""),
            "url": article.get("url", "")
        })

    return cleaned_news


def save_news(news, output_file):
    with open(output_file, "w", encoding="utf-8") as file:
        json.dump(news, file, indent=4)


if __name__ == "__main__":
    news = load_news("financial_news.json")

    cleaned_news = clean_news(news)

    save_news(cleaned_news, "cleaned_financial_news.json")

    print(f"Original Articles : {len(news)}")
    print(f"Cleaned Articles  : {len(cleaned_news)}")
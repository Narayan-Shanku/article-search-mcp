"""Shared search logic used by BOTH the FastAPI app and the MCP server.

Keeping it in one place means the API and the MCP tool always behave the same.
"""
import os
from pathlib import Path

# Folder of .txt articles. Defaults to ./articles next to this file,
# override with the ARTICLES_DIR environment variable.
ARTICLES_DIR = Path(os.environ.get("ARTICLES_DIR", Path(__file__).parent / "articles"))


def list_articles() -> list[dict]:
    """Return every article's id (file name without .txt) and title (first line)."""
    articles = []
    for path in sorted(ARTICLES_DIR.glob("*.txt")):
        text = path.read_text(encoding="utf-8")
        articles.append({"id": path.stem, "title": text.strip().splitlines()[0] if text.strip() else path.stem})
    return articles


def get_article(article_id: str) -> dict | None:
    """Return one article's full text, or None if it doesn't exist."""
    path = (ARTICLES_DIR / f"{article_id}.txt").resolve()
    if path.parent != ARTICLES_DIR.resolve() or not path.exists():  # blocks ../ tricks
        return None
    text = path.read_text(encoding="utf-8")
    return {"id": article_id, "title": text.strip().splitlines()[0], "content": text}


def search_articles(keyword: str, limit: int = 5) -> list[dict]:
    """Case-insensitive keyword search. Ranks by number of matches, returns snippets."""
    keyword = keyword.strip().lower()
    if not keyword:
        return []

    results = []
    for path in ARTICLES_DIR.glob("*.txt"):
        text = path.read_text(encoding="utf-8")
        lower = text.lower()
        count = lower.count(keyword)
        if count == 0:
            continue

        # Snippet: ~60 characters either side of the first match
        i = lower.find(keyword)
        start, end = max(0, i - 60), min(len(text), i + len(keyword) + 60)
        snippet = ("..." if start else "") + text[start:end].replace("\n", " ") + ("..." if end < len(text) else "")

        results.append({
            "id": path.stem,
            "title": text.strip().splitlines()[0],
            "matches": count,
            "snippet": snippet,
        })

    results.sort(key=lambda r: r["matches"], reverse=True)
    return results[:limit]

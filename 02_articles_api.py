"""Stage 1b - A real FastAPI app over the articles folder.
Run: uvicorn 02_articles_api:app --reload   then open http://127.0.0.1:8000/docs
"""
from fastapi import FastAPI, HTTPException, Query

import search

app = FastAPI(title="Article Search API", version="1.0")


@app.get("/articles")
def list_articles():
    """List all articles (id + title)."""
    return search.list_articles()


@app.get("/articles/search")
def search_articles(
    q: str = Query(..., min_length=2, description="Keyword to search for"),
    limit: int = Query(5, ge=1, le=20),
):
    """Keyword search across all articles, best matches first."""
    return {"query": q, "results": search.search_articles(q, limit)}


@app.get("/articles/{article_id}")
def get_article(article_id: str):
    """Full text of one article."""
    article = search.get_article(article_id)
    if article is None:
        raise HTTPException(status_code=404, detail=f"No article '{article_id}'")
    return article

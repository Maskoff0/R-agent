"""FastAPI entrypoint for the GitHub homepage clone."""

from fastapi import FastAPI
from app.homepage import get_homepage_data

app = FastAPI(title="gh-homepage", version="0.1.0")


@app.get("/")
async def root():
    data = get_homepage_data()
    return {
        "message": "Welcome to GitHub",
        "repository_count": data["repository_count"],
        "trending": data["trending"],
    }


@app.get("/health")
async def health():
    return {"status": "ok"}

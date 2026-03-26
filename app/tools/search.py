import os
from tavily import TavilyClient
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("TAVILY_API_KEY")

if not api_key:
    raise ValueError("TAVILY_API_KEY not found in .env")

client = TavilyClient(api_key=api_key)


def search_web(query: str, max_results: int = 7):
    response = client.search(
        query=query,
        search_depth="basic",
        max_results=max_results
    )

    results = []

    for r in response.get("results", []):
        results.append({
            "title": r.get("title"),
            "link": r.get("url"),
            "snippet": r.get("content")
        })

    return results
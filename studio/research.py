from __future__ import annotations

from datetime import datetime, timezone
from typing import Any


class WebResearcher:
    """Small, keyless metasearch adapter for gathering source leads in a notebook."""

    def __init__(self, timeout: int = 12):
        self.timeout = int(timeout)

    def search(self, queries: list[str], max_results_per_query: int = 4) -> dict[str, Any]:
        try:
            from ddgs import DDGS
        except ImportError as exc:
            raise RuntimeError("Install the ddgs package to enable live research: pip install ddgs") from exc

        results: list[dict[str, Any]] = []
        seen: set[str] = set()
        search_errors: list[str] = []

        engine = DDGS(timeout=self.timeout)
        for query in queries:
            query = str(query).strip()
            if not query:
                continue
            try:
                hits = engine.text(query, max_results=max_results_per_query)
                for hit in hits or []:
                    url = hit.get("href") or hit.get("url")
                    title = hit.get("title") or ""
                    snippet = hit.get("body") or hit.get("snippet") or ""
                    if not url or url in seen:
                        continue
                    if not str(url).startswith(("https://", "http://")):
                        continue
                    seen.add(url)
                    results.append({
                        "query": query,
                        "title": str(title)[:400],
                        "url": str(url),
                        "snippet": str(snippet)[:1800],
                        "published_at": hit.get("date") or hit.get("published") or None,
                    })
            except Exception as exc:
                search_errors.append(f"{query}: {type(exc).__name__}: {exc}")

        return {
            "retrieved_at": datetime.now(timezone.utc).isoformat(),
            "queries": queries,
            "results": results,
            "search_errors": search_errors,
        }

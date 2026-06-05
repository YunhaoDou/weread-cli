"""WeRead Agent Gateway client. Same shape as mcp-weread for consistency."""
import os
from typing import Optional

import httpx

from . import mock_data

WEREAD_AGENT_BASE = os.getenv("WEREAD_AGENT_BASE", "https://agent.weread.qq.com")


class WeReadClient:
    """Client for the official WeRead Agent Gateway with mock fallback."""

    def __init__(self, api_key: Optional[str] = None, mock: Optional[bool] = None):
        self.api_key = api_key or os.getenv("WEREAD_API_KEY")
        if mock is None:
            mock = os.getenv("WEREAD_MOCK") == "1" or not self.api_key
        self.mock = mock
        if not self.mock:
            self.http = httpx.Client(
                base_url=WEREAD_AGENT_BASE,
                headers={"Authorization": f"Bearer {self.api_key}"},
                timeout=20.0,
            )

    def _call(self, path: str, params: Optional[dict] = None) -> dict:
        resp = self.http.get(path, params=params or {})
        resp.raise_for_status()
        return resp.json()

    def get_bookshelf(self, limit: int = 50) -> list[dict]:
        if self.mock:
            return mock_data.BOOKSHELF[:limit]
        return self._call("/v1/bookshelf", {"limit": limit})

    def get_reading_stats(self, start_date: str, end_date: str) -> dict:
        if self.mock:
            return {k: v for k, v in mock_data.DAILY_STATS.items()
                    if start_date <= k <= end_date}
        return self._call("/v1/stats", {"start": start_date, "end": end_date})

    def get_highlights(self, book_title: Optional[str] = None, limit: int = 100) -> list[dict]:
        if self.mock:
            data = mock_data.HIGHLIGHTS
            if book_title:
                data = [h for h in data if book_title in h["book_title"]]
            return data[:limit]
        params = {"limit": limit}
        if book_title:
            params["book_title"] = book_title
        return self._call("/v1/highlights", params)

    def search_books(self, query: str, limit: int = 10) -> list[dict]:
        if self.mock:
            ql = query.lower()
            return [b for b in mock_data.BOOKSHELF
                    if ql in b["title"].lower() or ql in b["author"].lower()][:limit]
        return self._call("/v1/search", {"q": query, "limit": limit})

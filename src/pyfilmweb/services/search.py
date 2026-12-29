"""Serwis domenowy wyszukiwarki."""

from typing import Any

from ..models.search import SearchResponse
from ..transport import AsyncTransport, SyncTransport
from ._common import as_model


class SearchService:
    """Synchroniczne wyszukiwanie w bazie Filmweb."""

    def __init__(self, transport: SyncTransport) -> None:
        self._t = transport

    def all(self, query: str, page: int = 1) -> SearchResponse:
        data = self._t.get_json("/search", {"query": query, "page": page}) or {}
        return as_model(SearchResponse, data)

    def live(self, query: str) -> dict[str, Any]:
        return self._t.get_json("/live/search", {"query": query}) or {}

    def films(self, query: str, page: int = 1) -> dict[str, Any]:
        return self._t.get_json("/films/search", {"query": query, "page": page}) or {}

    def serials(self, query: str, page: int = 1) -> dict[str, Any]:
        return self._t.get_json("/serials/search", {"query": query, "page": page}) or {}

    def persons(self, query: str, page: int = 1) -> dict[str, Any]:
        return self._t.get_json("/persons/search", {"query": query, "page": page}) or {}


class AsyncSearchService:
    """Asynchroniczne wyszukiwanie w bazie Filmweb."""

    def __init__(self, transport: AsyncTransport) -> None:
        self._t = transport

    async def all(self, query: str, page: int = 1) -> SearchResponse:
        data = await self._t.get_json("/search", {"query": query, "page": page}) or {}
        return as_model(SearchResponse, data)

    async def live(self, query: str) -> dict[str, Any]:
        return await self._t.get_json("/live/search", {"query": query}) or {}

    async def films(self, query: str, page: int = 1) -> dict[str, Any]:
        return await self._t.get_json("/films/search", {"query": query, "page": page}) or {}

    async def serials(self, query: str, page: int = 1) -> dict[str, Any]:
        return await self._t.get_json("/serials/search", {"query": query, "page": page}) or {}

    async def persons(self, query: str, page: int = 1) -> dict[str, Any]:
        return await self._t.get_json("/persons/search", {"query": query, "page": page}) or {}

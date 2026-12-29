"""Warstwa transportowa HTTP (sync i async) oparta na httpx."""

from __future__ import annotations

import asyncio
import json
import time
from datetime import date
from typing import Any

import httpx

from .config import ClientConfig
from .exceptions import (
    FilmwebError,
    FilmwebHTTPError,
    FilmwebNotFoundError,
    FilmwebRateLimitError,
    FilmwebResponseError,
)

RETRYABLE_STATUS_CODES = frozenset({429, 500, 502, 503, 504})


def normalize_date(value: date | str | None, *, default_today: bool = False) -> str | None:
    """Normalizuje datę do formatu ISO YYYY-MM-DD."""
    if value is None:
        return date.today().isoformat() if default_today else None
    if isinstance(value, date):
        return value.isoformat()
    return value


def _clean_params(params: dict[str, Any] | None) -> dict[str, Any]:
    if not params:
        return {}
    return {k: v for k, v in params.items() if v is not None}


def _build_api_url(config: ClientConfig, endpoint: str) -> str:
    base = config.base_api_url.rstrip("/")
    path = endpoint if endpoint.startswith("/") else f"/{endpoint}"
    return f"{base}{path}"


def _build_web_url(config: ClientConfig, path: str) -> str:
    if path.startswith(("http://", "https://")):
        return path
    base = config.base_web_url.rstrip("/")
    rel = path if path.startswith("/") else f"/{path}"
    return f"{base}{rel}"


def _raise_for_status(response: httpx.Response) -> None:
    if response.is_success:
        return
    url = str(response.request.url)
    body = response.text
    status = response.status_code
    if status == 404:
        raise FilmwebNotFoundError(status, url, body)
    if status == 429:
        raise FilmwebRateLimitError(status, url, body)
    raise FilmwebHTTPError(status, url, body)


def _parse_json(response: httpx.Response) -> Any:
    if not response.content:
        return None
    text = response.text.strip()
    if not text:
        return None
    try:
        return json.loads(text)
    except json.JSONDecodeError as exc:
        raise FilmwebResponseError(f"Invalid JSON from {response.request.url}: {exc}") from exc


def _retry_delay(response: httpx.Response | None, attempt: int, backoff: float) -> float:
    if response is not None:
        retry_after = response.headers.get("Retry-After")
        if retry_after:
            try:
                return max(0.0, float(retry_after))
            except ValueError:
                pass
    return backoff * (2**attempt)


class SyncTransport:
    """Synchroniczny transport HTTP z keep-alive, timeoutem i retry."""

    def __init__(
        self,
        config: ClientConfig | None = None,
        client: httpx.Client | None = None,
    ) -> None:
        self.config = config or ClientConfig()
        self._owns_client = client is None
        self._client = client or httpx.Client(
            timeout=self.config.timeout,
            follow_redirects=True,
        )

    def _request_raw(
        self,
        url: str,
        *,
        headers: dict[str, str],
        params: dict[str, Any] | None = None,
    ) -> httpx.Response:
        clean = _clean_params(params)
        attempts = self.config.max_retries + 1
        last_exc: Exception | None = None

        for attempt in range(attempts):
            try:
                response = self._client.get(url, headers=headers, params=clean)
            except httpx.TransportError as exc:
                last_exc = exc
                if attempt + 1 < attempts:
                    time.sleep(_retry_delay(None, attempt, self.config.retry_backoff))
                    continue
                raise FilmwebError(f"Transport error for {url}: {exc}") from exc

            if response.status_code in RETRYABLE_STATUS_CODES and attempt + 1 < attempts:
                time.sleep(_retry_delay(response, attempt, self.config.retry_backoff))
                continue

            _raise_for_status(response)
            return response

        raise FilmwebError(f"Request failed for {url}: {last_exc}")

    def get_json(self, endpoint: str, params: dict[str, Any] | None = None) -> Any:
        url = _build_api_url(self.config, endpoint)
        response = self._request_raw(url, headers=self.config.api_headers(), params=params)
        return _parse_json(response)

    def get_html(self, path: str) -> str:
        url = _build_web_url(self.config, path)
        response = self._request_raw(url, headers=self.config.html_headers())
        return response.text

    def close(self) -> None:
        if self._owns_client:
            self._client.close()


class AsyncTransport:
    """Asynchroniczny transport HTTP z keep-alive, timeoutem i retry."""

    def __init__(
        self,
        config: ClientConfig | None = None,
        client: httpx.AsyncClient | None = None,
    ) -> None:
        self.config = config or ClientConfig()
        self._owns_client = client is None
        self._client = client or httpx.AsyncClient(
            timeout=self.config.timeout,
            follow_redirects=True,
        )

    async def _request_raw(
        self,
        url: str,
        *,
        headers: dict[str, str],
        params: dict[str, Any] | None = None,
    ) -> httpx.Response:
        clean = _clean_params(params)
        attempts = self.config.max_retries + 1
        last_exc: Exception | None = None

        for attempt in range(attempts):
            try:
                response = await self._client.get(url, headers=headers, params=clean)
            except httpx.TransportError as exc:
                last_exc = exc
                if attempt + 1 < attempts:
                    await asyncio.sleep(_retry_delay(None, attempt, self.config.retry_backoff))
                    continue
                raise FilmwebError(f"Transport error for {url}: {exc}") from exc

            if response.status_code in RETRYABLE_STATUS_CODES and attempt + 1 < attempts:
                await asyncio.sleep(_retry_delay(response, attempt, self.config.retry_backoff))
                continue

            _raise_for_status(response)
            return response

        raise FilmwebError(f"Request failed for {url}: {last_exc}")

    async def get_json(self, endpoint: str, params: dict[str, Any] | None = None) -> Any:
        url = _build_api_url(self.config, endpoint)
        response = await self._request_raw(url, headers=self.config.api_headers(), params=params)
        return _parse_json(response)

    async def get_html(self, path: str) -> str:
        url = _build_web_url(self.config, path)
        response = await self._request_raw(url, headers=self.config.html_headers())
        return response.text

    async def aclose(self) -> None:
        if self._owns_client:
            await self._client.aclose()

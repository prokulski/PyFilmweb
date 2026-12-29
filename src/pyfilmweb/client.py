"""Fasady klienta Filmweb: synchroniczna (FilmwebClient) i asynchroniczna (AsyncFilmwebClient)."""

from types import TracebackType

import httpx

from .config import ClientConfig
from .services import (
    AsyncCinemaService,
    AsyncFilmsService,
    AsyncPersonsService,
    AsyncSearchService,
    AsyncTvService,
    AsyncVodService,
    CinemaService,
    FilmsService,
    PersonsService,
    SearchService,
    TvService,
    VodService,
)
from .transport import AsyncTransport, SyncTransport


class FilmwebClient:
    """Synchroniczny klient wewnętrznego REST API Filmweb.pl (v1)."""

    def __init__(
        self,
        config: ClientConfig | None = None,
        *,
        http_client: httpx.Client | None = None,
    ) -> None:
        self.config = config or ClientConfig()
        self._transport = SyncTransport(config=self.config, client=http_client)
        self.films = FilmsService(self._transport)
        self.persons = PersonsService(self._transport)
        self.cinema = CinemaService(self._transport)
        self.vod = VodService(self._transport)
        self.tv = TvService(self._transport)
        self.search = SearchService(self._transport)

    def close(self) -> None:
        self._transport.close()

    def __enter__(self) -> "FilmwebClient":
        return self

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc: BaseException | None,
        tb: TracebackType | None,
    ) -> None:
        self.close()


class AsyncFilmwebClient:
    """Asynchroniczny klient wewnętrznego REST API Filmweb.pl (v1)."""

    def __init__(
        self,
        config: ClientConfig | None = None,
        *,
        http_client: httpx.AsyncClient | None = None,
    ) -> None:
        self.config = config or ClientConfig()
        self._transport = AsyncTransport(config=self.config, client=http_client)
        self.films = AsyncFilmsService(self._transport)
        self.persons = AsyncPersonsService(self._transport)
        self.cinema = AsyncCinemaService(self._transport)
        self.vod = AsyncVodService(self._transport)
        self.tv = AsyncTvService(self._transport)
        self.search = AsyncSearchService(self._transport)

    async def aclose(self) -> None:
        await self._transport.aclose()

    async def __aenter__(self) -> "AsyncFilmwebClient":
        return self

    async def __aexit__(
        self,
        exc_type: type[BaseException] | None,
        exc: BaseException | None,
        tb: TracebackType | None,
    ) -> None:
        await self.aclose()

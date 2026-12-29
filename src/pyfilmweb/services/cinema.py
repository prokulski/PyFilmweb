"""Serwis domenowy kin i repertuaru."""

from datetime import date
from typing import Any

from ..models.cinema import CinemaInfo, CinemaSummary, NearbyCinema, Seance
from ..transport import AsyncTransport, SyncTransport, normalize_date
from ._common import as_model, as_model_list


class CinemaService:
    """Synchroniczny dostęp do repertuaru kin."""

    def __init__(self, transport: SyncTransport) -> None:
        self._t = transport

    def get_nearby_geoip(self) -> list[NearbyCinema]:
        return as_model_list(NearbyCinema, self._t.get_json("/geoip/cinema"))

    def get_in_city(self, city_id: int) -> list[CinemaSummary]:
        return as_model_list(CinemaSummary, self._t.get_json(f"/city/{city_id}/cinemas"))

    def get_info(self, cinema_id: int) -> CinemaInfo:
        return as_model(CinemaInfo, self._t.get_json(f"/cinema/{cinema_id}/info"))

    def get_seances(self, cinema_id: int, on_date: date | str | None = None) -> list[Seance]:
        date_str = normalize_date(on_date, default_today=True)
        return as_model_list(
            Seance, self._t.get_json(f"/cinema/{cinema_id}/seances", {"date": date_str})
        )

    def get_film_cinemas_in_city(self, film_id: int, city_id: int) -> dict[str, Any]:
        return self._t.get_json(f"/film/{film_id}/cinemas/city/{city_id}") or {}

    def get_film_seances(
        self,
        film_id: int,
        cinema_id: int,
        on_date: date | str | None = None,
    ) -> list[Seance]:
        date_str = normalize_date(on_date, default_today=True)
        data = self._t.get_json(
            f"/film/{film_id}/cinemas/{cinema_id}/seances", {"date": date_str}
        )
        return as_model_list(Seance, data)


class AsyncCinemaService:
    """Asynchroniczny dostęp do repertuaru kin."""

    def __init__(self, transport: AsyncTransport) -> None:
        self._t = transport

    async def get_nearby_geoip(self) -> list[NearbyCinema]:
        return as_model_list(NearbyCinema, await self._t.get_json("/geoip/cinema"))

    async def get_in_city(self, city_id: int) -> list[CinemaSummary]:
        return as_model_list(CinemaSummary, await self._t.get_json(f"/city/{city_id}/cinemas"))

    async def get_info(self, cinema_id: int) -> CinemaInfo:
        return as_model(CinemaInfo, await self._t.get_json(f"/cinema/{cinema_id}/info"))

    async def get_seances(self, cinema_id: int, on_date: date | str | None = None) -> list[Seance]:
        date_str = normalize_date(on_date, default_today=True)
        data = await self._t.get_json(f"/cinema/{cinema_id}/seances", {"date": date_str})
        return as_model_list(Seance, data)

    async def get_film_cinemas_in_city(self, film_id: int, city_id: int) -> dict[str, Any]:
        return await self._t.get_json(f"/film/{film_id}/cinemas/city/{city_id}") or {}

    async def get_film_seances(
        self,
        film_id: int,
        cinema_id: int,
        on_date: date | str | None = None,
    ) -> list[Seance]:
        date_str = normalize_date(on_date, default_today=True)
        data = await self._t.get_json(
            f"/film/{film_id}/cinemas/{cinema_id}/seances", {"date": date_str}
        )
        return as_model_list(Seance, data)

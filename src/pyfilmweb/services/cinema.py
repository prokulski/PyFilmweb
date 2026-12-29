"""Serwis domenowy kin i repertuaru."""

from datetime import date

from ..models.cinema import (
    CinemaInfo,
    CinemaSummary,
    FilmCinemasInCity,
    NearbyCinema,
    Seance,
)
from ..transport import AsyncTransport, SyncTransport, normalize_date
from ._common import as_model, as_model_list


def _validate_lonlat(lon: float, lat: float) -> dict[str, float]:
    if not -180.0 <= lon <= 180.0:
        raise ValueError(f"lon must be in [-180, 180], got {lon!r}")
    if not -90.0 <= lat <= 90.0:
        raise ValueError(f"lat must be in [-90, 90], got {lat!r}")
    return {"latitude": lat, "longitude": lon}


class CinemaService:
    """Synchroniczny dostęp do repertuaru kin."""

    def __init__(self, transport: SyncTransport) -> None:
        self._t = transport

    def get_nearby_geoip(self) -> list[NearbyCinema]:
        """Najbliższe kina wg źródłowego IP serwera/maszyny wykonującej żądanie do Filmweb."""
        return as_model_list(NearbyCinema, self._t.get_json("/geoip/cinema"))

    def get_nearby_lonlat(self, lon: float, lat: float) -> list[NearbyCinema]:
        """Najbliższe kina dla wskazanych współrzędnych geograficznych (lon, lat)."""
        params = _validate_lonlat(lon, lat)
        return as_model_list(NearbyCinema, self._t.get_json("/geoip/cinema", params))

    def get_in_city(self, city_id: int) -> list[CinemaSummary]:
        return as_model_list(CinemaSummary, self._t.get_json(f"/city/{city_id}/cinemas"))

    def get_info(self, cinema_id: int) -> CinemaInfo:
        return as_model(CinemaInfo, self._t.get_json(f"/cinema/{cinema_id}/info"))

    def get_seances(self, cinema_id: int, on_date: date | str | None = None) -> list[Seance]:
        date_str = normalize_date(on_date, default_today=True)
        return as_model_list(
            Seance, self._t.get_json(f"/cinema/{cinema_id}/seances", {"date": date_str})
        )

    def get_film_cinemas_in_city(self, film_id: int, city_id: int) -> FilmCinemasInCity:
        data = self._t.get_json(f"/film/{film_id}/cinemas/city/{city_id}") or {}
        return as_model(FilmCinemasInCity, data)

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
        """Najbliższe kina wg źródłowego IP serwera/maszyny wykonującej żądanie do Filmweb."""
        return as_model_list(NearbyCinema, await self._t.get_json("/geoip/cinema"))

    async def get_nearby_lonlat(self, lon: float, lat: float) -> list[NearbyCinema]:
        """Najbliższe kina dla wskazanych współrzędnych geograficznych (lon, lat)."""
        params = _validate_lonlat(lon, lat)
        return as_model_list(NearbyCinema, await self._t.get_json("/geoip/cinema", params))

    async def get_in_city(self, city_id: int) -> list[CinemaSummary]:
        return as_model_list(CinemaSummary, await self._t.get_json(f"/city/{city_id}/cinemas"))

    async def get_info(self, cinema_id: int) -> CinemaInfo:
        return as_model(CinemaInfo, await self._t.get_json(f"/cinema/{cinema_id}/info"))

    async def get_seances(self, cinema_id: int, on_date: date | str | None = None) -> list[Seance]:
        date_str = normalize_date(on_date, default_today=True)
        data = await self._t.get_json(f"/cinema/{cinema_id}/seances", {"date": date_str})
        return as_model_list(Seance, data)

    async def get_film_cinemas_in_city(self, film_id: int, city_id: int) -> FilmCinemasInCity:
        data = await self._t.get_json(f"/film/{film_id}/cinemas/city/{city_id}") or {}
        return as_model(FilmCinemasInCity, data)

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

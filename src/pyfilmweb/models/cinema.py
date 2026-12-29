"""Modele Pydantic dla kin i seansów (repertuar)."""

from pydantic import AliasChoices, Field

from .base import FilmwebModel


class NearbyCinema(FilmwebModel):
    """Kino z endpointu /geoip/cinema."""

    id: int
    city: int
    distance: float | None = None
    iso_code: str | None = None


class CinemaSummary(FilmwebModel):
    """Kino na liście miasta (/city/{cityId}/cinemas)."""

    id: int
    name: str
    latitude: float | None = None
    longitude: float | None = None
    multiplex: str | None = None


class CinemaInfo(FilmwebModel):
    """Szczegóły kina (/cinema/{cinemaId}/info)."""

    name: str
    city: str | None = None
    street: str | None = None
    city_id: int | None = None
    lat: float | None = Field(default=None, validation_alias=AliasChoices("lat", "latitude"))
    lon: float | None = Field(default=None, validation_alias=AliasChoices("lon", "longitude"))


class FilmCinema(FilmwebModel):
    """Kino grające dany film z dostępnymi datami."""

    id: int
    name: str
    city: int | None = None
    dates: list[str] = Field(default_factory=list)
    latitude: float | None = None
    longitude: float | None = None
    multiplex: str | None = None


class FilmCinemasInCity(FilmwebModel):
    """Lista kin w mieście grających dany film (/film/{id}/cinemas/city/{cityId})."""

    cinemas: list[FilmCinema] = Field(default_factory=list)


class Seance(FilmwebModel):
    """Pojedynczy seans w kinie."""

    film: int | None = None
    date: str | None = None
    hours: str | None = None
    subtitles: str | None = None
    dubbing: str | None = None
    order_links: dict[str, str] = Field(default_factory=dict)

"""Modele Pydantic dla oferty i programów VOD."""

from datetime import datetime

from pydantic import Field

from .base import FilmwebModel


class VodProvider(FilmwebModel):
    """Platforma VOD (/vod/providers/list)."""

    id: int
    name: str
    display_name: str
    path: str | None = None
    order: int | None = None
    promoted: bool = False
    link: str | None = None
    abonaments: str | None = None
    has_films: bool = False
    has_serials: bool = False
    has_tvshows: bool = False
    original_producer: bool = False
    distributor: int | None = None
    country_code: str | None = None
    ranking_name: str | None = None


class VodPayment(FilmwebModel):
    """Opcja cenowa oferty VOD (cena w groszach)."""

    film_vod: int | None = None
    access_type: int | None = None
    currency: int | None = None
    price: int | None = None
    buy: bool = False
    rent: bool = False
    free: bool = False
    subscription: bool = False
    internet_tv: bool = False

    @property
    def price_pln(self) -> float | None:
        return self.price / 100 if self.price is not None else None


class VodOffer(FilmwebModel):
    """Dostępność filmu na platformie VOD (/vod/film/{filmId}/providers/list)."""

    id: int
    vod_provider: int
    film: int | None = None
    start: datetime | None = None
    end: datetime | None = None
    link: str | None = None
    external_id: str | None = None
    status: int | None = None
    payments: list[VodPayment] = Field(default_factory=list)
    start_set_manually: bool = False


class VodTopItem(FilmwebModel):
    """Pozycja z rankingu /vod/top."""

    film: int
    start: datetime | None = None
    incomplete_date: int | None = None
    count_want_to_see: int = 0


class VodOriginalRelease(FilmwebModel):
    """Premiera oryginalna VOD (/vod/originals/releases)."""

    film: int
    incomplete_date: int | None = None
    country: str | None = None
    count_want_to_see: int = 0

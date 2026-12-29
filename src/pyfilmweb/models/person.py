"""Modele Pydantic dla osób / twórców."""

from datetime import date

from pydantic import Field, computed_field

from ..cdn import get_person_photo_url
from .base import FilmwebModel, parse_date_int


class PersonPoster(FilmwebModel):
    """Zdjęcie profilowe osoby."""

    path: str | None = None
    origin: str | None = None
    author: str | None = None


class PersonInfo(FilmwebModel):
    """Podstawowe dane osoby (/person/{id}/info)."""

    id: int
    name: str | None = None
    poster: PersonPoster | None = None
    sex: int | None = None
    can_vote: bool | None = None
    can_have_forum: bool | None = None

    @computed_field
    @property
    def photo_url(self) -> str | None:
        return get_person_photo_url(self.poster.path if self.poster else None, size=2)


class PersonPreviewInfo(FilmwebModel):
    """Sekcja `info` w /person/{id}/preview."""

    birth_date_int: int | None = None
    death_date_int: int | None = None
    new: bool | None = None

    @property
    def birth_date(self) -> date | None:
        return parse_date_int(self.birth_date_int)

    @property
    def death_date(self) -> date | None:
        return parse_date_int(self.death_date_int)


class Birthplace(FilmwebModel):
    """Miejsce urodzenia osoby."""

    country: int | None = None
    city_name: str | None = None


class PersonPreview(FilmwebModel):
    """Rozszerzony podgląd osoby (/person/{id}/preview)."""

    id: int
    name: str | None = None
    sex: int | None = None
    info: PersonPreviewInfo | None = None
    birthplace: Birthplace | None = None
    films_known_for: list[int] = Field(default_factory=list)
    main_profession: str | None = None
    poster: PersonPoster | None = None

    @computed_field
    @property
    def photo_url(self) -> str | None:
        return get_person_photo_url(self.poster.path if self.poster else None, size=2)


class PersonRoleRating(FilmwebModel):
    """Ocena filmu w filmografii osoby (/person/{id}/roles/{profession}/ratings)."""

    id: int
    film: int
    count: int = 0
    rate: float | None = None
    entity_name: str | None = None

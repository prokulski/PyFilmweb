"""Modele Pydantic dla wyszukiwarki i słowników."""

from pydantic import Field

from .base import FilmwebModel


class SearchCount(FilmwebModel):
    """Liczba wyników wyszukiwania w kategorii."""

    type: str
    count: int


class CastMemberRef(FilmwebModel):
    """Skrócona referencja do aktora/twórcy w wynikach wyszukiwania."""

    id: int
    name: str


class SearchHit(FilmwebModel):
    """Pojedynczy wynik wyszukiwania."""

    id: int
    type: str
    matched_title: str | None = None
    matched_name: str | None = None
    matched_lang: str | None = None
    film_main_cast: list[CastMemberRef] = Field(default_factory=list)

    @property
    def display_title(self) -> str | None:
        return self.matched_title or self.matched_name


class SearchResponse(FilmwebModel):
    """Odpowiedź globalnej wyszukiwarki (/search)."""

    search_counts: list[SearchCount] = Field(default_factory=list)
    search_hits: list[SearchHit] = Field(default_factory=list)


class SearchCategoryResponse(FilmwebModel):
    """Odpowiedź wyszukiwania per kategoria lub live (/live/search, /films/search, ...)."""

    total: int = 0
    search_hits: list[SearchHit] = Field(default_factory=list)


class GenreName(FilmwebModel):
    text: str


class Genre(FilmwebModel):
    """Pozycja słownika gatunków (/genres)."""

    id: int
    name: GenreName | None = None
    name_key: str | None = None

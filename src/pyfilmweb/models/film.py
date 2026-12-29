"""Modele Pydantic dla filmów, seriali, ocen i wątków forum."""

from datetime import date

from pydantic import Field, computed_field

from ..cdn import get_poster_url
from .base import FilmwebModel, MarkupEntity, ParsedText, parse_date_int


class FilmInfo(FilmwebModel):
    """Podstawowe metadane tytułu (/title/{id}/info)."""

    id: int
    title: str | None = None
    original_title: str | None = None
    year: int | None = None
    type: str | None = None
    sub_type: str | None = None
    poster_path: str | None = None

    @computed_field
    @property
    def poster_url(self) -> str | None:
        return get_poster_url(self.poster_path, size=3)


class FilmDescription(FilmwebModel):
    """Opis fabuły (/film/{id}/description)."""

    id: int | None = None
    synopsis: str | None = None

    def parse_synopsis(self) -> ParsedText:
        """Zwraca opis bez znaczników Filmweb oraz listę referencji (np. person/film)."""
        from ..parsers.markup import parse_markup

        return parse_markup(self.synopsis)

    @property
    def plain_synopsis(self) -> str | None:
        """Opis fabuły oczyszczony ze znaczników Filmweb."""
        if self.synopsis is None:
            return None
        return self.parse_synopsis().text

    @property
    def synopsis_entities(self) -> list[MarkupEntity]:
        """Lista encji (typ, id, etykieta) występujących w opisie fabuły."""
        return self.parse_synopsis().entities


class FilmRating(FilmwebModel):
    """Ocena społeczności i rozkład głosów 1-10 (/film/{id}/rating)."""

    id: int | None = None
    count: int = 0
    rate: float | None = None
    count_want_to_see: int = 0
    count_vote1: int = Field(default=0, alias="countVote1")
    count_vote2: int = Field(default=0, alias="countVote2")
    count_vote3: int = Field(default=0, alias="countVote3")
    count_vote4: int = Field(default=0, alias="countVote4")
    count_vote5: int = Field(default=0, alias="countVote5")
    count_vote6: int = Field(default=0, alias="countVote6")
    count_vote7: int = Field(default=0, alias="countVote7")
    count_vote8: int = Field(default=0, alias="countVote8")
    count_vote9: int = Field(default=0, alias="countVote9")
    count_vote10: int = Field(default=0, alias="countVote10")

    @property
    def vote_distribution(self) -> dict[int, int]:
        return {
            1: self.count_vote1,
            2: self.count_vote2,
            3: self.count_vote3,
            4: self.count_vote4,
            5: self.count_vote5,
            6: self.count_vote6,
            7: self.count_vote7,
            8: self.count_vote8,
            9: self.count_vote9,
            10: self.count_vote10,
        }


class CriticsRating(FilmwebModel):
    """Ocena i liczba ocen krytyków (/film/{id}/critics/rating)."""

    count: int = 0
    rate: float | None = None


class ReleaseDate(FilmwebModel):
    """Pojedyncza data premiery w /film/{id}/dates."""

    date_int: int | None = None
    country: str | None = None
    description: str | None = None
    cinemas_release: bool | None = None

    @property
    def as_date(self) -> date | None:
        return parse_date_int(self.date_int)


class FilmDates(FilmwebModel):
    """Daty premier filmu (/film/{id}/dates)."""

    world_release_date: ReleaseDate | None = None
    world_public_release_date: ReleaseDate | None = None
    polish_release_date: ReleaseDate | None = None
    polish_public_release_date: ReleaseDate | None = None


class FilmCounters(FilmwebModel):
    """Liczniki zasobów powiązanych z filmem (/film/{id}/counters)."""

    awards: int = 0
    nominations: int = 0
    photos: int = 0
    relateds: int = 0
    episodes: int = 0
    posters: int = 0
    videos: int = 0
    role_counts: dict[str, int] = Field(default_factory=dict)
    new: bool = False


class FilmRole(FilmwebModel):
    """Rola osoby w filmie (/film/{id}/roles/{profession})."""

    id: int
    person: int
    profession: str | None = None
    film_entity_name: str | None = None
    position: int | None = None
    attributes: int | None = None
    polish_dubbing: bool | None = None


class BoxOffice(FilmwebModel):
    """Wyniki box office (/film/{id}/box-office)."""

    production_budget: int | None = None
    total_usa_gross: int | None = Field(default=None, alias="totalUSAGross")
    total_world_gross: int | None = None
    still_grossing: bool | None = None
    world_position: int | None = None
    international_position: int | None = None
    budget_position: int | None = None
    usa_position: int | None = Field(default=None, alias="usaposition")


class MostAnticipatedFilm(FilmwebModel):
    """Pozycja z rankingu najbardziej oczekiwanych filmów."""

    id: int
    count_want_to_see: int = 0


class ForumTopic(FilmwebModel):
    """Wątek z forum/dyskusji filmu sparsowany ze strony HTML."""

    topic_id: int
    title: str
    url: str

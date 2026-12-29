"""Modele Pydantic dla osób / twórców."""

from datetime import date

from pydantic import Field, computed_field

from ..cdn import get_person_photo_url
from .base import FilmwebModel, MarkupEntity, ParsedText, parse_date_int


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


class PersonBiography(FilmwebModel):
    """Biografia osoby (/person/{id}/biographies)."""

    id: int | None = None
    person: int | None = None
    user: int | None = None
    description: str | None = None

    def parse_description(self) -> ParsedText:
        """Zwraca biografię bez znaczników Filmweb oraz listę referencji."""
        from ..parsers.markup import parse_markup

        return parse_markup(self.description)

    @property
    def plain_description(self) -> str | None:
        if self.description is None:
            return None
        return self.parse_description().text

    @property
    def description_entities(self) -> list[MarkupEntity]:
        return self.parse_description().entities


class AwardCategory(FilmwebModel):
    """Kategoria nagrody."""

    id: int | None = None
    name: str | None = None
    priority: int | None = None
    person_related: bool | None = None
    video_related: bool | None = None


class AwardRef(FilmwebModel):
    """Statuetka / nagroda."""

    id: int | None = None
    name: str | None = None
    priority: int | None = None
    path: str | None = None


class AwardOrganization(FilmwebModel):
    """Organizacja / festiwal przyznający nagrodę."""

    id: int | None = None
    name: str | None = None
    priority: int | None = None
    festival_with_votes: bool | None = None
    block_questionnaire_results: bool | None = None


class PersonAward(FilmwebModel):
    """Nagroda lub nominacja osoby (/person/{id}/awards)."""

    won: bool | None = None
    film: int | None = None
    category: AwardCategory | None = None
    award: AwardRef | None = None
    organization: AwardOrganization | None = None


class PersonCounters(FilmwebModel):
    """Liczniki zasobów osoby (/person/{id}/counters)."""

    descriptions: int = 0
    awards: int = 0
    nominations: int = 0
    photos: int = 0
    curiosities: int = 0
    posters: int = 0
    video: int = 0
    role_counts: dict[str, int] = Field(default_factory=dict)
    productions_count: int = 0


class PersonRole(FilmwebModel):
    """Pozycja filmografii osoby (/person/{id}/roles/{profession})."""

    id: int
    film: int
    film_entity_name: str | None = None
    title_year: int | None = None
    profession: str | None = None


class PersonRoleRating(FilmwebModel):
    """Ocena filmu w filmografii osoby (/person/{id}/roles/{profession}/ratings)."""

    id: int
    film: int
    count: int = 0
    rate: float | None = None
    entity_name: str | None = None

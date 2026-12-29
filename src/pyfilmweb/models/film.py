"""Modele Pydantic dla filmów, seriali, ocen, mediów i wątków forum."""

from datetime import date, datetime

from pydantic import Field, computed_field

from ..cdn import get_photo_url, get_poster_url, get_video_stream_url
from .base import FilmwebModel, MarkupEntity, ParsedText, parse_date_int
from .search import CastMemberRef, Genre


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


class FilmTitleEntry(FilmwebModel):
    """Tytuł filmu w określonym języku/kraju."""

    title: str
    country: str | None = None
    lang: str | None = None
    original: bool | None = None


class FilmPlot(FilmwebModel):
    """Krótki opis (plot) w podglądzie filmu."""

    synopsis: str | None = None
    source_type: int | None = None
    author: str | None = None


class FilmPoster(FilmwebModel):
    """Plakat filmu w podglądzie lub sezonie serialu."""

    id: int | None = None
    lang: str | None = None
    country: str | None = None
    path: str | None = None
    file_extension: str | None = None

    @computed_field
    @property
    def url(self) -> str | None:
        return get_poster_url(self.path, size=3)


class FilmPhoto(FilmwebModel):
    """Zdjęcie / kadr z galerii filmu (/film/{id}/photos)."""

    id: int
    source_path: str | None = None
    file_extension: str | None = None
    max_dimension_index: int | None = None
    film: int | None = None
    episode_id: int | None = None

    @computed_field
    @property
    def photo_url(self) -> str | None:
        return get_photo_url(self.source_path, size=2)


class FilmCoverPhoto(FilmwebModel):
    """Zdjęcie okładkowe (cover) w podglądzie filmu."""

    id: int | None = None
    photo: FilmPhoto | None = None
    mobile_path: str | None = None
    vertical_displacement_in_percent: int | None = None


class CountryRef(FilmwebModel):
    """Kraj produkcji filmu."""

    id: int | None = None
    code: str


class FilmPreview(FilmwebModel):
    """Rozszerzony podgląd filmu (/film/{id}/preview)."""

    id: int | None = None
    title: FilmTitleEntry | None = None
    original_title: FilmTitleEntry | None = None
    year: int | None = None
    entity_name: str | None = None
    sub_type: str | None = None
    duration: int | None = None
    countries: list[CountryRef] = Field(default_factory=list)
    genres: list[Genre] = Field(default_factory=list)
    main_cast: list[CastMemberRef] = Field(default_factory=list)
    directors: list[CastMemberRef] = Field(default_factory=list)
    plot: FilmPlot | None = None
    plot_or_description_synopsis: str | None = None
    poster: FilmPoster | None = None
    cover_photo: FilmCoverPhoto | None = None
    site_recommends: bool | None = None

    @property
    def country_codes(self) -> list[str]:
        return [c.code for c in self.countries]

    @property
    def genre_names(self) -> list[str]:
        return [g.name.text for g in self.genres if g.name]

    @computed_field
    @property
    def poster_url(self) -> str | None:
        return get_poster_url(self.poster.path if self.poster else None, size=3)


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


class CharacterName(FilmwebModel):
    """Nazwa postaci w danym języku/lokalizacji."""

    name: str
    locale: str | None = None


class RoleCharacter(FilmwebModel):
    """Postać przypisana do roli aktorskiej."""

    names: list[CharacterName] = Field(default_factory=list)


class ActorCharacters(FilmwebModel):
    """Postacie grane przez aktora w ramach jednej roli (/film/{id}/role/actors/characters)."""

    role: int
    role_characters: list[RoleCharacter] = Field(default_factory=list)

    @property
    def character_names(self) -> list[str]:
        return [n.name for rc in self.role_characters for n in rc.names]


class TopRole(FilmwebModel):
    """Główna, wysoko oceniana rola aktorska (/film/{id}/top-roles)."""

    id: int
    person: int
    count: int = 0
    rate: float | None = None
    profession: str | None = None


class FilmVideo(FilmwebModel):
    """Zwiastun lub materiał wideo filmu (/film/{id}/videos)."""

    id: int
    name: str | None = None
    type: str | None = None
    timestamp: datetime | None = None
    thumbnail: str | None = None
    comments: int = 0


class WebVideoSource(FilmwebModel):
    """Bezpośredni plik strumienia wideo (/webVideo/{videoId}/sources)."""

    path: str
    mime_type: str | None = None
    height: int | None = None

    @computed_field
    @property
    def stream_url(self) -> str | None:
        return get_video_stream_url(self.path)


class FilmCuriosity(FilmwebModel):
    """Ciekawostka o filmie (/film/{id}/curiosities)."""

    id: int
    curiosity: str | None = None
    category: int | None = None

    def parse_curiosity(self) -> ParsedText:
        """Zwraca treść ciekawostki bez znaczników oraz listę referencji."""
        from ..parsers.markup import parse_markup

        return parse_markup(self.curiosity)

    @property
    def plain_curiosity(self) -> str | None:
        if self.curiosity is None:
            return None
        return self.parse_curiosity().text

    @property
    def curiosity_entities(self) -> list[MarkupEntity]:
        return self.parse_curiosity().entities


class EpisodeAirDate(FilmwebModel):
    """Data emisji odcinka w sezonie serialu."""

    episode_id: int | None = None
    air_date_int: int | None = None
    country: str | None = None

    @property
    def as_date(self) -> date | None:
        return parse_date_int(self.air_date_int)


class SerialSeason(FilmwebModel):
    """Sezon serialu (/serial/{serialId}/seasons)."""

    id: int
    film: int | None = None
    season_number: int | None = None
    year_start: int | None = None
    year_end: int | None = None
    poster: FilmPoster | None = None
    first_episode_air_date: EpisodeAirDate | None = None
    world_first_episode_air_date: EpisodeAirDate | None = None
    photo: FilmPhoto | None = None
    title_key: str | None = None


class Festival(FilmwebModel):
    """Festiwal filmowy lub organizacja nagród (/awards/festivals)."""

    id: int
    name: str | None = None
    full_name: str | None = None
    path: str | None = None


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


class CinemaPremiereDay(FilmwebModel):
    """Dzień premier kinowych z listą ID filmów (/film/premieres/cinema)."""

    premiere_date: date
    film_ids: list[int] = Field(default_factory=list)


class MostAnticipatedFilm(FilmwebModel):
    """Pozycja z rankingu najbardziej oczekiwanych filmów."""

    id: int
    count_want_to_see: int = 0


class ForumTopic(FilmwebModel):
    """Wątek z forum/dyskusji filmu sparsowany ze strony HTML."""

    topic_id: int
    title: str
    url: str

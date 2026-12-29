"""Serwis domenowy filmów, seriali, ocen i odkrywania."""

from datetime import date

from ..config import Profession
from ..models.film import (
    ActorCharacters,
    BoxOffice,
    CinemaPremiereDay,
    CriticsRating,
    Festival,
    FilmCounters,
    FilmCuriosity,
    FilmDates,
    FilmDescription,
    FilmInfo,
    FilmPhoto,
    FilmPreview,
    FilmRating,
    FilmRole,
    FilmVideo,
    ForumTopic,
    MostAnticipatedFilm,
    SerialSeason,
    TopRole,
    WebVideoSource,
)
from ..models.search import Genre
from ..parsers.forum import build_forum_path, build_forum_path_from_info, parse_forum_topics
from ..transport import AsyncTransport, SyncTransport
from ._common import as_model, as_model_list, as_optional_model, enum_value


class FilmsService:
    """Synchroniczny dostęp do zasobów filmów, seriali i rankingów."""

    def __init__(self, transport: SyncTransport) -> None:
        self._t = transport

    def get_info(self, film_id: int) -> FilmInfo:
        return as_model(FilmInfo, self._t.get_json(f"/title/{film_id}/info"))

    def get_preview(self, film_id: int) -> FilmPreview:
        return as_model(FilmPreview, self._t.get_json(f"/film/{film_id}/preview") or {})

    def get_description(self, film_id: int) -> FilmDescription | None:
        return as_optional_model(FilmDescription, self._t.get_json(f"/film/{film_id}/description"))

    def get_rating(self, film_id: int) -> FilmRating:
        data = self._t.get_json(f"/film/{film_id}/rating")
        if not data:
            return FilmRating(id=film_id)
        return as_model(FilmRating, data)

    def get_critics_rating(self, film_id: int) -> CriticsRating:
        """Zwraca liczbę ocen i średnią krytyków (lub count=0, rate=None przy braku danych)."""
        data = self._t.get_json(f"/film/{film_id}/critics/rating")
        if not data:
            return CriticsRating(count=0, rate=None)
        return as_model(CriticsRating, data)

    def get_critics_ids(self, film_id: int) -> list[int]:
        """Lista ID użytkowników-krytyków powiązanych z filmem."""
        return list(self._t.get_json(f"/film/{film_id}/critics") or [])

    def get_dates(self, film_id: int) -> FilmDates:
        return as_model(FilmDates, self._t.get_json(f"/film/{film_id}/dates") or {})

    def get_counters(self, film_id: int) -> FilmCounters:
        return as_model(FilmCounters, self._t.get_json(f"/film/{film_id}/counters") or {})

    def get_roles(
        self,
        film_id: int,
        profession: Profession | str = Profession.DIRECTOR,
    ) -> list[FilmRole]:
        prof = enum_value(profession)
        return as_model_list(FilmRole, self._t.get_json(f"/film/{film_id}/roles/{prof}"))

    def get_actor_characters(self, film_id: int) -> list[ActorCharacters]:
        data = self._t.get_json(f"/film/{film_id}/role/actors/characters")
        return as_model_list(ActorCharacters, data)

    def get_top_roles(self, film_id: int) -> list[TopRole]:
        return as_model_list(TopRole, self._t.get_json(f"/film/{film_id}/top-roles"))

    def get_box_office(self, film_id: int) -> BoxOffice | None:
        return as_optional_model(BoxOffice, self._t.get_json(f"/film/{film_id}/box-office"))

    def get_videos(self, film_id: int) -> list[FilmVideo]:
        return as_model_list(FilmVideo, self._t.get_json(f"/film/{film_id}/videos"))

    def get_web_video_sources(self, video_id: int) -> list[WebVideoSource]:
        return as_model_list(WebVideoSource, self._t.get_json(f"/webVideo/{video_id}/sources"))

    def get_photos(self, film_id: int) -> list[FilmPhoto]:
        return as_model_list(FilmPhoto, self._t.get_json(f"/film/{film_id}/photos"))

    def get_curiosities(self, film_id: int) -> list[FilmCuriosity]:
        return as_model_list(FilmCuriosity, self._t.get_json(f"/film/{film_id}/curiosities"))

    def get_forum_topics(self, film_path_or_id: str | int) -> list[ForumTopic]:
        if isinstance(film_path_or_id, int) and not isinstance(film_path_or_id, bool):
            info = self.get_info(film_path_or_id)
            url_path = build_forum_path_from_info(film_path_or_id, info.title, info.year)
        else:
            url_path = build_forum_path(str(film_path_or_id))
        html_content = self._t.get_html(url_path)
        return parse_forum_topics(html_content, base_web_url=self._t.config.base_web_url)

    def get_serial_seasons(self, serial_id: int) -> list[SerialSeason]:
        return as_model_list(SerialSeason, self._t.get_json(f"/serial/{serial_id}/seasons"))

    def get_serial_season_rating(self, serial_id: int, season_number: int = 1) -> FilmRating:
        data = self._t.get_json(f"/serial/{serial_id}/season/{season_number}/rating")
        if not data:
            return FilmRating(id=serial_id)
        return as_model(FilmRating, data)

    def get_festivals(self) -> list[Festival]:
        return as_model_list(Festival, self._t.get_json("/awards/festivals"))

    def get_cinema_premieres(self) -> list[CinemaPremiereDay]:
        raw = self._t.get_json("/film/premieres/cinema") or {}
        return [
            CinemaPremiereDay(premiere_date=date.fromisoformat(day), film_ids=list(ids))
            for day, ids in sorted(raw.items())
        ]

    def get_popular_in_cinema(self) -> list[int]:
        return list(self._t.get_json("/film/popular/in-cinema") or [])

    def get_most_anticipated(self) -> list[MostAnticipatedFilm]:
        data = self._t.get_json("/ratings/film/most-want-to-see")
        return as_model_list(MostAnticipatedFilm, data)

    def get_genres(self) -> list[Genre]:
        return as_model_list(Genre, self._t.get_json("/genres"))


class AsyncFilmsService:
    """Asynchroniczny dostęp do zasobów filmów, seriali i rankingów."""

    def __init__(self, transport: AsyncTransport) -> None:
        self._t = transport

    async def get_info(self, film_id: int) -> FilmInfo:
        return as_model(FilmInfo, await self._t.get_json(f"/title/{film_id}/info"))

    async def get_preview(self, film_id: int) -> FilmPreview:
        return as_model(FilmPreview, await self._t.get_json(f"/film/{film_id}/preview") or {})

    async def get_description(self, film_id: int) -> FilmDescription | None:
        data = await self._t.get_json(f"/film/{film_id}/description")
        return as_optional_model(FilmDescription, data)

    async def get_rating(self, film_id: int) -> FilmRating:
        data = await self._t.get_json(f"/film/{film_id}/rating")
        if not data:
            return FilmRating(id=film_id)
        return as_model(FilmRating, data)

    async def get_critics_rating(self, film_id: int) -> CriticsRating:
        """Zwraca liczbę ocen i średnią krytyków (lub count=0, rate=None przy braku danych)."""
        data = await self._t.get_json(f"/film/{film_id}/critics/rating")
        if not data:
            return CriticsRating(count=0, rate=None)
        return as_model(CriticsRating, data)

    async def get_critics_ids(self, film_id: int) -> list[int]:
        """Lista ID użytkowników-krytyków powiązanych z filmem."""
        return list(await self._t.get_json(f"/film/{film_id}/critics") or [])

    async def get_dates(self, film_id: int) -> FilmDates:
        return as_model(FilmDates, await self._t.get_json(f"/film/{film_id}/dates") or {})

    async def get_counters(self, film_id: int) -> FilmCounters:
        return as_model(FilmCounters, await self._t.get_json(f"/film/{film_id}/counters") or {})

    async def get_roles(
        self,
        film_id: int,
        profession: Profession | str = Profession.DIRECTOR,
    ) -> list[FilmRole]:
        prof = enum_value(profession)
        return as_model_list(FilmRole, await self._t.get_json(f"/film/{film_id}/roles/{prof}"))

    async def get_actor_characters(self, film_id: int) -> list[ActorCharacters]:
        data = await self._t.get_json(f"/film/{film_id}/role/actors/characters")
        return as_model_list(ActorCharacters, data)

    async def get_top_roles(self, film_id: int) -> list[TopRole]:
        return as_model_list(TopRole, await self._t.get_json(f"/film/{film_id}/top-roles"))

    async def get_box_office(self, film_id: int) -> BoxOffice | None:
        return as_optional_model(BoxOffice, await self._t.get_json(f"/film/{film_id}/box-office"))

    async def get_videos(self, film_id: int) -> list[FilmVideo]:
        return as_model_list(FilmVideo, await self._t.get_json(f"/film/{film_id}/videos"))

    async def get_web_video_sources(self, video_id: int) -> list[WebVideoSource]:
        data = await self._t.get_json(f"/webVideo/{video_id}/sources")
        return as_model_list(WebVideoSource, data)

    async def get_photos(self, film_id: int) -> list[FilmPhoto]:
        return as_model_list(FilmPhoto, await self._t.get_json(f"/film/{film_id}/photos"))

    async def get_curiosities(self, film_id: int) -> list[FilmCuriosity]:
        return as_model_list(FilmCuriosity, await self._t.get_json(f"/film/{film_id}/curiosities"))

    async def get_forum_topics(self, film_path_or_id: str | int) -> list[ForumTopic]:
        if isinstance(film_path_or_id, int) and not isinstance(film_path_or_id, bool):
            info = await self.get_info(film_path_or_id)
            url_path = build_forum_path_from_info(film_path_or_id, info.title, info.year)
        else:
            url_path = build_forum_path(str(film_path_or_id))
        html_content = await self._t.get_html(url_path)
        return parse_forum_topics(html_content, base_web_url=self._t.config.base_web_url)

    async def get_serial_seasons(self, serial_id: int) -> list[SerialSeason]:
        return as_model_list(SerialSeason, await self._t.get_json(f"/serial/{serial_id}/seasons"))

    async def get_serial_season_rating(self, serial_id: int, season_number: int = 1) -> FilmRating:
        data = await self._t.get_json(f"/serial/{serial_id}/season/{season_number}/rating")
        if not data:
            return FilmRating(id=serial_id)
        return as_model(FilmRating, data)

    async def get_festivals(self) -> list[Festival]:
        return as_model_list(Festival, await self._t.get_json("/awards/festivals"))

    async def get_cinema_premieres(self) -> list[CinemaPremiereDay]:
        raw = await self._t.get_json("/film/premieres/cinema") or {}
        return [
            CinemaPremiereDay(premiere_date=date.fromisoformat(day), film_ids=list(ids))
            for day, ids in sorted(raw.items())
        ]

    async def get_popular_in_cinema(self) -> list[int]:
        return list(await self._t.get_json("/film/popular/in-cinema") or [])

    async def get_most_anticipated(self) -> list[MostAnticipatedFilm]:
        data = await self._t.get_json("/ratings/film/most-want-to-see")
        return as_model_list(MostAnticipatedFilm, data)

    async def get_genres(self) -> list[Genre]:
        return as_model_list(Genre, await self._t.get_json("/genres"))

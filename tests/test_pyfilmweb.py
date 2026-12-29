"""Testy jednostkowe klienta, modeli Pydantic, transportu i parsera forum."""

from __future__ import annotations

import json
from datetime import date

import httpx
import pytest

from pyfilmweb import (
    AsyncFilmwebClient,
    BoxOffice,
    CinemaInfo,
    ClientConfig,
    CriticsRating,
    FilmwebClient,
    FilmwebNotFoundError,
    FilmwebRateLimitError,
    FilmwebResponseError,
    MarkupEntity,
    Profession,
    get_person_photo_url,
    get_poster_url,
    get_video_stream_url,
    parse_markup,
    strip_markup,
)
from pyfilmweb.models import FilmDescription, PersonPreviewInfo, ReleaseDate, VodPayment
from pyfilmweb.parsers import build_forum_path, parse_forum_topics


def _json_response(
    payload: object,
    status: int = 200,
    headers: dict[str, str] | None = None,
) -> httpx.Response:
    return httpx.Response(
        status_code=status,
        headers=headers or {"content-type": "application/json"},
        content=json.dumps(payload).encode("utf-8"),
    )


def _sync_client(handler, config: ClientConfig | None = None) -> FilmwebClient:
    http_client = httpx.Client(transport=httpx.MockTransport(handler))
    return FilmwebClient(config=config, http_client=http_client)


def _async_client(handler, config: ClientConfig | None = None) -> AsyncFilmwebClient:
    http_client = httpx.AsyncClient(transport=httpx.MockTransport(handler))
    return AsyncFilmwebClient(config=config, http_client=http_client)


def test_client_config_validation() -> None:
    with pytest.raises(ValueError, match="timeout"):
        ClientConfig(timeout=0)
    with pytest.raises(ValueError, match="max_retries"):
        ClientConfig(max_retries=-1)
    with pytest.raises(ValueError, match="retry_backoff"):
        ClientConfig(retry_backoff=-0.1)


def test_cdn_helpers() -> None:
    assert get_poster_url(None) is None
    assert get_poster_url("/95/09/9509/1.$.jpg", size=3) == "https://fwcdn.pl/fpo/95/09/9509/1.3.jpg"
    assert get_person_photo_url("27/63/1.$.jpg", size=2) == "https://fwcdn.pl/ppo/27/63/1.2.jpg"
    assert get_video_stream_url("/abc.mp4") == "https://fwcdn.pl/video/abc.mp4"
    assert get_poster_url("https://example.com/p.jpg") == "https://example.com/p.jpg"
    with pytest.raises(ValueError, match="size"):
        get_poster_url("/a.$.jpg", size=4)


def test_critics_rating_handles_null_empty_and_valid() -> None:
    def handler(request: httpx.Request) -> httpx.Response:
        if request.url.path.endswith("/9509/critics/rating"):
            return _json_response({"count": 75, "rate": 7.56, "futureField": "ignored"})
        if request.url.path.endswith("/10117433/critics/rating"):
            return httpx.Response(200, content=b"null")
        return httpx.Response(200, content=b"")

    with _sync_client(handler) as client:
        assert client.films.get_critics_rating(9509) == CriticsRating(count=75, rate=7.56)
        assert client.films.get_critics_rating(10117433) == CriticsRating(count=0, rate=None)
        assert client.films.get_critics_rating(999) == CriticsRating(count=0, rate=None)


def test_film_rating_and_box_office_aliases() -> None:
    def handler(request: httpx.Request) -> httpx.Response:
        if request.url.path.endswith("/rating"):
            return _json_response(
                {
                    "id": 9509,
                    "count": 100,
                    "rate": 7.8,
                    "countWantToSee": 50,
                    "countVote1": 1,
                    "countVote10": 20,
                }
            )
        return _json_response(
            {
                "productionBudget": 60_000_000,
                "totalUSAGross": 269_948_241,
                "totalWorldGross": 490_227_919,
                "usaposition": 151,
            }
        )

    with _sync_client(handler) as client:
        rating = client.films.get_rating(9509)
        assert rating.count_want_to_see == 50
        assert rating.vote_distribution[1] == 1
        assert rating.vote_distribution[10] == 20
        box = client.films.get_box_office(9509)
        assert isinstance(box, BoxOffice)
        assert box.total_usa_gross == 269_948_241
        assert box.usa_position == 151


def test_model_helpers_and_alias_choices() -> None:
    c1 = CinemaInfo.model_validate({"name": "Kinoteka", "lat": 52.23, "lon": 21.0})
    c2 = CinemaInfo.model_validate({"name": "Atlantic", "latitude": 52.23, "longitude": 21.01})
    assert c1.lat == 52.23 and c1.lon == 21.0
    assert c2.lat == 52.23 and c2.lon == 21.01

    assert ReleaseDate(date_int=20010422).as_date == date(2001, 4, 22)
    assert ReleaseDate(date_int=99999999).as_date is None
    assert PersonPreviewInfo(birth_date_int=19761018).birth_date == date(1976, 10, 18)
    assert VodPayment(price=700, rent=True).price_pln == 7.0
    assert VodPayment(price=None).price_pln is None


def test_error_handling_and_retry() -> None:
    calls = {"429": 0}

    def handler(request: httpx.Request) -> httpx.Response:
        if request.url.path.endswith("/404"):
            return httpx.Response(404, text="not found")
        if request.url.path.endswith("/bad-json"):
            return httpx.Response(200, text="{not json")
        if request.url.path.endswith("/retry-ok"):
            calls["429"] += 1
            if calls["429"] == 1:
                return httpx.Response(429, headers={"Retry-After": "0"})
            return _json_response({"count": 2, "rate": 8.0})
        return httpx.Response(429, headers={"Retry-After": "0"})

    cfg = ClientConfig(max_retries=1, retry_backoff=0.0)
    with _sync_client(handler, config=cfg) as client:
        with pytest.raises(FilmwebNotFoundError):
            client._transport.get_json("/404")
        with pytest.raises(FilmwebResponseError):
            client._transport.get_json("/bad-json")
        assert client._transport.get_json("/retry-ok") == {"count": 2, "rate": 8.0}
        with pytest.raises(FilmwebRateLimitError):
            client._transport.get_json("/always-429")


def test_forum_parser_handles_attribute_order_multiline_and_entities() -> None:
    html = """
    <div>
      <a
        class="foo forumTopic__title"
        href="/film/Shrek-2001-9509/discussion/Najlepszy+cytat,12345"
      >
        Najlepszy <span>cytat &amp; scena</span>
      </a>
      <a href="/film/Shrek-2001-9509/discussion/Drugi,67890" class="forumTopic__title">
        Drugi wątek
      </a>
      <a href="/other/link" class="other">Ignoruj</a>
    </div>
    """
    topics = parse_forum_topics(html)
    assert len(topics) == 2
    assert topics[0].topic_id == 12345
    assert topics[0].title == "Najlepszy cytat & scena"
    assert topics[0].url == "https://www.filmweb.pl/film/Shrek-2001-9509/discussion/Najlepszy+cytat,12345"
    assert topics[1].topic_id == 67890
    assert build_forum_path("/film/Shrek-2001-9509") == "/film/Shrek-2001-9509/discussion"


def test_services_new_endpoints_and_dates() -> None:
    seen_params: list[tuple[str, dict[str, str]]] = []

    def handler(request: httpx.Request) -> httpx.Response:
        seen_params.append((request.url.path, dict(request.url.params)))
        if request.url.path.endswith("/film/9509/critics"):
            return _json_response([2920047, 761870])
        if request.url.path.endswith("/person/1852763/roles/director/ratings"):
            return _json_response(
                [{"id": 1, "film": 779211, "count": 110, "rate": 7.3, "entityName": "film"}]
            )
        if request.url.path.endswith("/seances"):
            return _json_response([{"film": 3486, "date": "2026-12-29", "hours": "18.00"}])
        if request.url.path.endswith("/tv-guide"):
            return _json_response([{"title": "Wiadomości", "duration": 30}])
        return _json_response([])

    with _sync_client(handler) as client:
        assert client.films.get_critics_ids(9509) == [2920047, 761870]
        ratings = client.persons.get_role_ratings(1852763, Profession.DIRECTOR)
        assert len(ratings) == 1 and ratings[0].film == 779211
        seances = client.cinema.get_seances(55, on_date=date(2026, 12, 29))
        assert seances[0].hours == "18.00"
        guide = client.tv.get_guide(1, on_date=date(2026, 12, 29))
        assert guide[0].title == "Wiadomości"

    assert any(p == {"date": "2026-12-29"} for _, p in seen_params)


async def test_async_client_services() -> None:
    def handler(request: httpx.Request) -> httpx.Response:
        if request.url.path.endswith("/10117433/critics/rating"):
            return httpx.Response(200, content=b"null")
        if request.url.path.endswith("/9509/critics/rating"):
            return _json_response({"count": 75, "rate": 7.56})
        if request.url.path.endswith("/search"):
            return _json_response(
                {
                    "searchCounts": [{"type": "film", "count": 10}],
                    "searchHits": [{"id": 9509, "type": "film", "matchedTitle": "Shrek"}],
                }
            )
        if request.url.path.endswith("/vod/film/9509/providers/list"):
            return _json_response(
                [{"id": 1, "vodProvider": 2, "payments": [{"price": 990, "rent": True}]}]
            )
        return httpx.Response(404)

    async with _async_client(handler) as client:
        assert await client.films.get_critics_rating(9509) == CriticsRating(count=75, rate=7.56)
        assert await client.films.get_critics_rating(10117433) == CriticsRating(count=0, rate=None)
        search = await client.search.all("shrek")
        assert search.search_hits[0].display_title == "Shrek"
        offers = await client.vod.get_film_offers(9509)
        assert offers[0].payments[0].price_pln == 9.9


def test_markup_parser_and_film_description_helpers() -> None:
    raw = (
        "[person=361479]Oskar Schindler[/person] oparty na filmie "
        "[film=662784]Performer[/film] oraz [person=361479]Oskara\nSchindlera[/person]."
    )
    parsed = parse_markup(raw)
    assert parsed.text == "Oskar Schindler oparty na filmie Performer oraz Oskara\nSchindlera."
    assert parsed.entities == [
        MarkupEntity(kind="person", id=361479, label="Oskar Schindler"),
        MarkupEntity(kind="film", id=662784, label="Performer"),
        MarkupEntity(kind="person", id=361479, label="Oskara\nSchindlera"),
    ]
    assert strip_markup(raw) == parsed.text
    assert parse_markup(None).text == ""
    assert parse_markup(None).entities == []

    desc = FilmDescription(id=1211, synopsis=raw)
    assert desc.plain_synopsis == parsed.text
    assert desc.synopsis_entities == parsed.entities
    assert FilmDescription(id=1, synopsis=None).plain_synopsis is None
    assert Profession.VOICES.value == "voices"


def test_cinema_get_nearby_lonlat_and_validation() -> None:
    captured: list[dict[str, str]] = []

    def handler(request: httpx.Request) -> httpx.Response:
        captured.append(dict(request.url.params))
        return _json_response([{"id": 1810, "city": 2, "distance": 0.36}])

    with _sync_client(handler) as client:
        res = client.cinema.get_nearby_lonlat(19.94, 50.06)
        assert len(res) == 1
        assert res[0].id == 1810 and res[0].city == 2 and res[0].iso_code is None
        with pytest.raises(ValueError, match="lon"):
            client.cinema.get_nearby_lonlat(181.0, 50.0)
        with pytest.raises(ValueError, match="lat"):
            client.cinema.get_nearby_lonlat(19.94, 91.0)

    assert captured == [{"latitude": "50.06", "longitude": "19.94"}]


async def test_async_cinema_get_nearby_lonlat() -> None:
    def handler(request: httpx.Request) -> httpx.Response:
        assert request.url.params["latitude"] == "54.35"
        assert request.url.params["longitude"] == "18.65"
        return _json_response([{"id": 3051, "city": 5, "distance": 0.31}])

    async with _async_client(handler) as client:
        res = await client.cinema.get_nearby_lonlat(18.65, 54.35)
        assert res[0].city == 5


def test_newly_typed_models_across_services() -> None:
    def handler(request: httpx.Request) -> httpx.Response:
        path = request.url.path
        if path.endswith("/film/1211/preview"):
            return _json_response(
                {
                    "id": 1211,
                    "duration": 195,
                    "countries": [{"id": 53, "code": "US"}],
                    "genres": [{"id": 6, "name": {"text": "Dramat"}}],
                    "poster": {"path": "/12/11/1211/7876866_1.$.jpg"},
                }
            )
        if path.endswith("/role/actors/characters"):
            return _json_response(
                [{"role": 1, "roleCharacters": [{"names": [{"name": "Oskar Schindler"}]}]}]
            )
        if path.endswith("/top-roles"):
            return _json_response([{"id": 7737, "person": 171, "count": 8794, "rate": 9.4}])
        if path.endswith("/videos"):
            return _json_response([{"id": 75121, "name": "Zwiastun", "type": "trailer"}])
        if path.endswith("/webVideo/75121/sources"):
            return _json_response([{"path": "/f/59/test.mp4", "height": 1080}])
        if path.endswith("/photos"):
            return _json_response([{"id": 183279, "sourcePath": "/12/11/1211/183279_4.$.jpg"}])
        if path.endswith("/curiosities"):
            return _json_response(
                [{"id": 11, "curiosity": "[person=106]Spielberg[/person] test", "category": 1}]
            )
        if path.endswith("/serial/430668/seasons"):
            return _json_response(
                [
                    {
                        "id": 1,
                        "seasonNumber": 1,
                        "firstEpisodeAirDate": {"episodeId": 12142, "airDateInt": 20080120},
                    }
                ]
            )
        if path.endswith("/awards/festivals"):
            return _json_response([{"id": 25, "name": "Cannes"}])
        if path.endswith("/person/1852763/biographies"):
            return _json_response(
                [{"id": 1, "description": "[film=662784]Performer[/film] bio"}]
            )
        if path.endswith("/person/1852763/awards"):
            return _json_response(
                [{"won": True, "film": 876866, "award": {"id": 62, "name": "Złote Lwy"}}]
            )
        if path.endswith("/person/1852763/counters"):
            return _json_response({"awards": 7, "nominations": 37, "productionsCount": 8})
        if path.endswith("/person/1852763/roles/director"):
            return _json_response([{"id": 1, "film": 10065024, "titleYear": 2026}])
        if path.endswith("/cinemas/city/28"):
            return _json_response(
                {"cinemas": [{"id": 40, "name": "Luna", "dates": ["2026-12-29"]}]}
            )
        if path.endswith("/films/search"):
            return _json_response(
                {"total": 1, "searchHits": [{"id": 9509, "type": "film", "matchedTitle": "Shrek"}]}
            )
        if path.endswith("/film/premieres/cinema"):
            return _json_response({"2027-01-08": [1471], "2027-01-01": [10058563, 10062007]})
        return httpx.Response(404)

    with _sync_client(handler) as client:
        prev = client.films.get_preview(1211)
        assert prev.country_codes == ["US"]
        assert prev.genre_names == ["Dramat"]
        assert prev.duration == 195
        assert prev.poster_url == "https://fwcdn.pl/fpo/12/11/1211/7876866_1.3.jpg"

        chars = client.films.get_actor_characters(1211)
        assert chars[0].character_names == ["Oskar Schindler"]
        assert client.films.get_top_roles(1211)[0].person == 171
        assert client.films.get_videos(1211)[0].id == 75121
        assert client.films.get_web_video_sources(75121)[0].stream_url == "https://fwcdn.pl/video/f/59/test.mp4"
        assert client.films.get_photos(1211)[0].photo_url == "https://fwcdn.pl/fph/12/11/1211/183279_4.2.jpg"

        cur = client.films.get_curiosities(1211)[0]
        assert cur.plain_curiosity == "Spielberg test"
        assert cur.curiosity_entities[0].id == 106

        season = client.films.get_serial_seasons(430668)[0]
        assert season.first_episode_air_date is not None
        assert season.first_episode_air_date.as_date == date(2008, 1, 20)
        assert client.films.get_festivals()[0].name == "Cannes"

        bio = client.persons.get_biographies(1852763)[0]
        assert bio.plain_description == "Performer bio"
        assert bio.description_entities[0].kind == "film"
        assert client.persons.get_awards(1852763)[0].won is True
        assert client.persons.get_counters(1852763).productions_count == 8
        assert client.persons.get_roles(1852763)[0].film == 10065024

        in_city = client.cinema.get_film_cinemas_in_city(1211, 28)
        assert in_city.cinemas[0].name == "Luna"

        search_films = client.search.films("shrek")
        assert search_films.total == 1
        assert search_films.search_hits[0].display_title == "Shrek"

        premieres = client.films.get_cinema_premieres()
        assert len(premieres) == 2
        assert premieres[0].premiere_date == date(2027, 1, 1)
        assert premieres[0].film_ids == [10058563, 10062007]
        assert premieres[1].premiere_date == date(2027, 1, 8)

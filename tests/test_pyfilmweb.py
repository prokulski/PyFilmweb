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

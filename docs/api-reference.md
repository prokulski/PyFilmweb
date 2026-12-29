# Referencja API

Wszystkie publiczne symbole można importować bezpośrednio z pakietu `pyfilmweb` (dystrybucja `PyFilmWeb`).

---

## Klienci (fasady)

### `FilmwebClient(config=None, *, http_client=None)`

Synchroniczny klient oparty na `httpx.Client`. Wspiera context manager (`with FilmwebClient() as client:`).

- `config: ClientConfig | None` — domyślnie `ClientConfig()`.
- `http_client: httpx.Client | None` — opcjonalny zewnętrzny klient (np. z `httpx.MockTransport`, proxy lub customowymi limitami). Gdy przekazany, `close()` go nie zamyka.
- `close() -> None` — zamyka wewnętrzny `httpx.Client`.

### `AsyncFilmwebClient(config=None, *, http_client=None)`

Asynchroniczny klient oparty na `httpx.AsyncClient`. Wspiera context manager (`async with AsyncFilmwebClient() as client:`).

- `config: ClientConfig | None` — domyślnie `ClientConfig()`.
- `http_client: httpx.AsyncClient | None` — opcjonalny zewnętrzny klient async. Gdy przekazany, `aclose()` go nie zamyka.
- `await aclose() -> None` — zamyka wewnętrzny `httpx.AsyncClient`.

Atrybuty obu klientów: `config`, `films`, `persons`, `cinema`, `vod`, `tv`, `search`.

---

## Konfiguracja i enumy

### `ClientConfig` (`@dataclass(frozen=True, slots=True)`)

| Pole | Typ | Domyślna wartość | Walidacja |
|---|---|---|---|
| `locale` | `str` | `"pl"` | Wysyłane jako nagłówek `x-locale` i `Accept-Language` |
| `user_agent` | `str` | `DEFAULT_USER_AGENT` | Nagłówek `User-Agent` |
| `base_api_url` | `str` | `"https://www.filmweb.pl/api/v1"` | Bazowy URL REST API |
| `base_web_url` | `str` | `"https://www.filmweb.pl"` | Bazowy URL stron HTML (forum) |
| `timeout` | `float` | `15.0` | `> 0` (sekundy) |
| `max_retries` | `int` | `2` | `>= 0` (dla `429`, `500`, `502`, `503`, `504` i `TransportError`) |
| `retry_backoff` | `float` | `0.5` | `>= 0` (baza `backoff * 2**attempt`, jeśli brak `Retry-After`) |

Metody pomocnicze: `api_headers() -> dict[str, str]`, `html_headers() -> dict[str, str]`.

### `Profession(StrEnum)`

`DIRECTOR` (`"director"`), `SCREENWRITER` (`"screenwriter"`), `ACTORS` (`"actors"`), `CINEMATOGRAPHER` (`"cinematographer"`), `MUSIC` (`"music"`), `PRODUCER` (`"producer"`), `MONTAGE` (`"montage"`), `COSTUME_DESIGNER` (`"costumeDesigner"`), `SOUND` (`"sound"`), `PRODUCTION_DESIGNER` (`"productionDesigner"`), `ORIGINAL_MATERIALS` (`"originalMaterials"`).

### `VodItemType(StrEnum)`

`FILM` (`"film"`), `SERIAL` (`"serial"`).

---

## Wyjątki

| Wyjątek | Dziedziczy po | Kiedy rzucany | Dodatkowe atrybuty |
|---|---|---|---|
| `FilmwebError` | `Exception` | Błąd transportu lub baza dla pozostałych wyjątków | — |
| `FilmwebHTTPError` | `FilmwebError` | Odpowiedź HTTP spoza zakresu 2xx (po retry) | `status_code`, `url`, `body` |
| `FilmwebNotFoundError` | `FilmwebHTTPError` | HTTP `404` | `status_code`, `url`, `body` |
| `FilmwebRateLimitError` | `FilmwebHTTPError` | HTTP `429` (po wyczerpaniu retry) | `status_code`, `url`, `body` |
| `FilmwebResponseError` | `FilmwebError` | Nieprawidłowy JSON w odpowiedzi | — |

---

## Helpery CDN (`fwcdn.pl`)

Wszystkie funkcje zwracają `None`, gdy `path` jest `None` lub pusty. Pełne URL-e (`http://`, `https://`) są zwracane bez zmian. Brakujący początkowy `/` jest dodawany automatycznie. Dla obrazów `size` musi należeć do `(1, 2, 3)` (`1` = mały, `2` = średni, `3` = duży/oryginał); inna wartość rzuca `ValueError`.

| Funkcja | Repo CDN | Domyślny `size` |
|---|---|---:|
| `get_poster_url(poster_path: str \| None, size: int = 3) -> str \| None` | `https://fwcdn.pl/fpo` | `3` |
| `get_person_photo_url(photo_path: str \| None, size: int = 2) -> str \| None` | `https://fwcdn.pl/ppo` | `2` |
| `get_photo_url(source_path: str \| None, size: int = 1) -> str \| None` | `https://fwcdn.pl/fph` | `1` |
| `get_video_stream_url(source_path: str \| None) -> str \| None` | `https://fwcdn.pl/video` | brak |

Dostępny jest też słownik stałych `CDN_REPOS: dict[str, str]`.

---

## Serwisy domenowe

W `AsyncFilmwebClient` wszystkie poniższe metody mają identyczne nazwy i sygnatury, ale są korutynami (`async def` — wywołujesz je z `await`).

### `client.films` (`FilmsService` / `AsyncFilmsService`)

| Metoda | Zwracany typ | Endpoint API / strona | Uwagi |
|---|---|---|---|
| `get_info(film_id: int)` | `FilmInfo` | `GET /title/{film_id}/info` | Podstawowe metadane + `poster_url` |
| `get_preview(film_id: int)` | `dict[str, Any]` | `GET /film/{film_id}/preview` | `{}` przy pustej odpowiedzi |
| `get_description(film_id: int)` | `FilmDescription \| None` | `GET /film/{film_id}/description` | `None` przy braku opisu |
| `get_rating(film_id: int)` | `FilmRating` | `GET /film/{film_id}/rating` | `FilmRating(id=film_id)` przy pustej odpowiedzi |
| `get_critics_rating(film_id: int)` | `CriticsRating` | `GET /film/{film_id}/critics/rating` | Zawsze `CriticsRating(count=0, rate=None)` przy `null`/pustym body |
| `get_critics_ids(film_id: int)` | `list[int]` | `GET /film/{film_id}/critics` | Lista ID użytkowników-krytyków |
| `get_dates(film_id: int)` | `FilmDates` | `GET /film/{film_id}/dates` | Daty premier (`world`, `polish`, ...) |
| `get_counters(film_id: int)` | `FilmCounters` | `GET /film/{film_id}/counters` | Liczniki nagród, zdjęć, ról itp. |
| `get_roles(film_id: int, profession: Profession \| str = Profession.DIRECTOR)` | `list[FilmRole]` | `GET /film/{film_id}/roles/{profession}` | Osoby przypisane do profesji |
| `get_actor_characters(film_id: int)` | `list[dict[str, Any]]` | `GET /film/{film_id}/role/actors/characters` | Mapowanie ról na nazwy postaci |
| `get_top_roles(film_id: int)` | `list[dict[str, Any]]` | `GET /film/{film_id}/top-roles` | Główne role z ocenami |
| `get_box_office(film_id: int)` | `BoxOffice \| None` | `GET /film/{film_id}/box-office` | `None` przy braku danych |
| `get_videos(film_id: int)` | `list[dict[str, Any]]` | `GET /film/{film_id}/videos` | Zwiastuny i klipy |
| `get_web_video_sources(video_id: int)` | `list[dict[str, Any]]` | `GET /webVideo/{video_id}/sources` | Bezpośrednie strumienie MP4/HLS |
| `get_photos(film_id: int)` | `list[dict[str, Any]]` | `GET /film/{film_id}/photos` | Kadry i galeria |
| `get_curiosities(film_id: int)` | `list[dict[str, Any]]` | `GET /film/{film_id}/curiosities` | Ciekawostki |
| `get_forum_topics(film_path_or_id: str \| int)` | `list[ForumTopic]` | HTML `/film/.../discussion` | Dla `int` (nie `bool`) pobiera najpierw `get_info` |
| `get_serial_seasons(serial_id: int)` | `list[dict[str, Any]]` | `GET /serial/{serial_id}/seasons` | Lista sezonów serialu |
| `get_serial_season_rating(serial_id: int, season_number: int = 1)` | `FilmRating` | `GET /serial/{serial_id}/season/{season_number}/rating` | Ocena sezonu serialu |
| `get_festivals()` | `list[dict[str, Any]]` | `GET /awards/festivals` | Festiwale i nagrody |
| `get_cinema_premieres()` | `dict[str, list[int]]` | `GET /film/premieres/cinema` | Kalendarz premier kinowych (`YYYY-MM-DD -> [id]`) |
| `get_popular_in_cinema()` | `list[int]` | `GET /film/popular/in-cinema` | ID filmów popularnych w kinach |
| `get_most_anticipated()` | `list[MostAnticipatedFilm]` | `GET /ratings/film/most-want-to-see` | Ranking „chcę zobaczyć” |
| `get_genres()` | `list[Genre]` | `GET /genres` | Słownik gatunków |

> **Uwaga o krytykach:** API Filmweb udostępnia zagregowaną ocenę i liczbę ocen (`get_critics_rating`) oraz listę ID użytkowników-krytyków (`get_critics_ids`), ale nie udostępnia w `/api/v1` pojedynczych ocen poszczególnych krytyków ani ich rozkładu 1–10.

### `client.persons` (`PersonsService` / `AsyncPersonsService`)

| Metoda | Zwracany typ | Endpoint API |
|---|---|---|
| `get_info(person_id: int)` | `PersonInfo` | `GET /person/{person_id}/info` |
| `get_preview(person_id: int)` | `PersonPreview` | `GET /person/{person_id}/preview` |
| `get_biographies(person_id: int)` | `list[dict[str, Any]]` | `GET /person/{person_id}/biographies` |
| `get_awards(person_id: int)` | `list[dict[str, Any]]` | `GET /person/{person_id}/awards` |
| `get_counters(person_id: int)` | `dict[str, Any]` | `GET /person/{person_id}/counters` |
| `get_roles(person_id: int, profession: Profession \| str = Profession.DIRECTOR)` | `list[dict[str, Any]]` | `GET /person/{person_id}/roles/{profession}` |
| `get_role_ratings(person_id: int, profession: Profession \| str = Profession.DIRECTOR)` | `list[PersonRoleRating]` | `GET /person/{person_id}/roles/{profession}/ratings` |

### `client.cinema` (`CinemaService` / `AsyncCinemaService`)

Parametr `on_date: date | str | None = None` przyjmuje obiekt `datetime.date` lub string `YYYY-MM-DD`; przy `None` używana jest dzisiejsza data.

| Metoda | Zwracany typ | Endpoint API |
|---|---|---|
| `get_nearby_geoip()` | `list[NearbyCinema]` | `GET /geoip/cinema` |
| `get_in_city(city_id: int)` | `list[CinemaSummary]` | `GET /city/{city_id}/cinemas` |
| `get_info(cinema_id: int)` | `CinemaInfo` | `GET /cinema/{cinema_id}/info` |
| `get_seances(cinema_id: int, on_date: date \| str \| None = None)` | `list[Seance]` | `GET /cinema/{cinema_id}/seances?date=...` |
| `get_film_cinemas_in_city(film_id: int, city_id: int)` | `dict[str, Any]` | `GET /film/{film_id}/cinemas/city/{city_id}` |
| `get_film_seances(film_id: int, cinema_id: int, on_date: date \| str \| None = None)` | `list[Seance]` | `GET /film/{film_id}/cinemas/{cinema_id}/seances?date=...` |

### `client.vod` (`VodService` / `AsyncVodService`)

| Metoda | Zwracany typ | Endpoint API |
|---|---|---|
| `get_providers(country_code: str = "PL")` | `list[VodProvider]` | `GET /vod/providers/list?countryCode=...` |
| `get_film_offers(film_id: int)` | `list[VodOffer]` | `GET /vod/film/{film_id}/providers/list` |
| `get_top(date_from: date \| str, date_until: date \| str, country_code: str = "PL")` | `list[VodTopItem]` | `GET /vod/top?from=...&until=...&countryCode=...` |
| `get_original_releases(item_type: VodItemType \| str = VodItemType.FILM, date_from: date \| str \| None = None, date_until: date \| str \| None = None, country: str = "PL")` | `list[VodOriginalRelease]` | `GET /vod/originals/releases?type=...&country=...&from=...&until=...` |

### `client.tv` (`TvService` / `AsyncTvService`)

| Metoda | Zwracany typ | Endpoint API |
|---|---|---|
| `get_channels()` | `list[TvChannel]` | `GET /channels` |
| `get_popular_channels()` | `list[TvChannel]` | `GET /popular-channels` |
| `get_guide(channel_id: int, on_date: date \| str \| None = None)` | `list[TvProgram]` | `GET /channels/{channel_id}/tv-guide?date=...` |

### `client.search` (`SearchService` / `AsyncSearchService`)

| Metoda | Zwracany typ | Endpoint API |
|---|---|---|
| `all(query: str, page: int = 1)` | `SearchResponse` | `GET /search?query=...&page=...` |
| `live(query: str)` | `dict[str, Any]` | `GET /live/search?query=...` |
| `films(query: str, page: int = 1)` | `dict[str, Any]` | `GET /films/search?query=...&page=...` |
| `serials(query: str, page: int = 1)` | `dict[str, Any]` | `GET /serials/search?query=...&page=...` |
| `persons(query: str, page: int = 1)` | `dict[str, Any]` | `GET /persons/search?query=...&page=...` |

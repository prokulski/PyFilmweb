# Referencja API

Wszystkie publiczne symbole można importować bezpośrednio z pakietu `pyfilmweb` (dystrybucja `PyFilmWeb`).

## Spis treści

- [Klienci: `FilmwebClient` i `AsyncFilmwebClient`](#klienci-fasady)
- [Konfiguracja, enumy i wyjątki](#konfiguracja-i-enumy)
- [Helpery CDN i parser znaczników](#helpery-cdn-fwcdnpl)
- [`client.films` (24 metody)](#clientfilms--filmy-seriale-oceny-i-rankingi)
- [`client.persons` (7 metod)](#clientpersons--osoby-i-twórcy)
- [`client.cinema` (6 metod)](#clientcinema--kina-i-repertuar)
- [`client.vod` (4 metody)](#clientvod--platformy-i-oferty-vod)
- [`client.tv` (3 metody)](#clienttv--kanały-i-program-telewizyjny)
- [`client.search` (5 metod)](#clientsearch--wyszukiwarka)

> **Wariant async:** w `AsyncFilmwebClient` wszystkie metody serwisów mają identyczne nazwy i parametry, ale są korutynami — wywołujesz je z `await`, np. `await client.films.get_info(1211)`.

---

## Klienci (fasady)

### `FilmwebClient(config=None, *, http_client=None)`

Synchroniczny klient oparty na `httpx.Client` (keep-alive). Zamykaj go przez `with` lub `close()`.

```python
from pyfilmweb import ClientConfig, FilmwebClient

config = ClientConfig(timeout=10.0, max_retries=3)
with FilmwebClient(config=config) as client:
    info = client.films.get_info(1211)
    print(info.title, info.year)
```

- `config: ClientConfig | None` — domyślnie `ClientConfig()`.
- `http_client: httpx.Client | None` — opcjonalny zewnętrzny klient (np. proxy, customowe limity lub `httpx.MockTransport` w testach). Gdy przekazany, `close()` go nie zamyka.

### `AsyncFilmwebClient(config=None, *, http_client=None)`

Asynchroniczny klient oparty na `httpx.AsyncClient`. Zamykaj go przez `async with` lub `await aclose()`.

```python
import asyncio
from pyfilmweb import AsyncFilmwebClient

async def main() -> None:
    async with AsyncFilmwebClient() as client:
        info, critics = await asyncio.gather(
            client.films.get_info(1211),
            client.films.get_critics_rating(1211),
        )
        print(info.title, critics.rate, critics.count)

asyncio.run(main())
```

Atrybuty obu klientów: `config`, `films`, `persons`, `cinema`, `vod`, `tv`, `search`.

---

## Konfiguracja i enumy

### `ClientConfig` (`@dataclass(frozen=True, slots=True)`)

| Pole | Typ | Domyślnie | Przeznaczenie |
|---|---|---|---|
| `locale` | `str` | `"pl"` | Nagłówek `x-locale` i `Accept-Language` |
| `user_agent` | `str` | `DEFAULT_USER_AGENT` | Nagłówek `User-Agent` |
| `base_api_url` | `str` | `"https://www.filmweb.pl/api/v1"` | Adres bazowy REST API |
| `base_web_url` | `str` | `"https://www.filmweb.pl"` | Adres bazowy stron HTML (forum) |
| `timeout` | `float` | `15.0` | Timeout HTTP w sekundach (`> 0`) |
| `max_retries` | `int` | `2` | Liczba ponowień dla `429`, `5xx` i `TransportError` (`>= 0`) |
| `retry_backoff` | `float` | `0.5` | Baza opóźnienia `backoff * 2**attempt`, gdy brak `Retry-After` (`>= 0`) |

Metody pomocnicze: `api_headers() -> dict[str, str]`, `html_headers() -> dict[str, str]`.

### `Profession(StrEnum)`

Nazwy profesji używane w `films.get_roles`, `persons.get_roles` i `persons.get_role_ratings`:

`DIRECTOR` (`"director"`), `SCREENWRITER` (`"screenwriter"`), `ACTORS` (`"actors"`), `VOICES` (`"voices"` — obsada głosowa filmów animowanych), `CINEMATOGRAPHER` (`"cinematographer"`), `MUSIC` (`"music"`), `PRODUCER` (`"producer"`), `MONTAGE` (`"montage"`), `COSTUME_DESIGNER` (`"costumeDesigner"`), `SOUND` (`"sound"`), `PRODUCTION_DESIGNER` (`"productionDesigner"`), `ORIGINAL_MATERIALS` (`"originalMaterials"`).

### `VodItemType(StrEnum)`

Typ tytułu w `vod.get_original_releases`: `FILM` (`"film"`), `SERIAL` (`"serial"`).

---

## Wyjątki

| Wyjątek | Dziedziczy po | Kiedy rzucany | Atrybuty |
|---|---|---|---|
| `FilmwebError` | `Exception` | Błąd sieci/transportu lub baza dla reszty | — |
| `FilmwebHTTPError` | `FilmwebError` | Kod HTTP spoza 2xx (po retry) | `status_code`, `url`, `body` |
| `FilmwebNotFoundError` | `FilmwebHTTPError` | HTTP `404` | `status_code`, `url`, `body` |
| `FilmwebRateLimitError` | `FilmwebHTTPError` | HTTP `429` (po wyczerpaniu retry) | `status_code`, `url`, `body` |
| `FilmwebResponseError` | `FilmwebError` | Niepoprawny JSON w odpowiedzi | — |

```python
from pyfilmweb import FilmwebClient, FilmwebNotFoundError

with FilmwebClient() as client:
    try:
        client.films.get_info(999999999)
    except FilmwebNotFoundError as exc:
        print(f"Brak zasobu ({exc.status_code}): {exc.url}")
```

---

## Helpery CDN (`fwcdn.pl`)

Zamieniają ścieżki względne zwracane przez API (z symbolem `$` zamiast rozmiaru) na pełne adresy URL w CDN. Dla `None` / pustego stringa zwracają `None`. Dla już pełnych URL-i zwracają wartość bez zmian. Dla obrazów `size` musi wynosić `1` (mały), `2` (średni) lub `3` (duży/oryginał).

```python
from pyfilmweb import get_person_photo_url, get_photo_url, get_poster_url, get_video_stream_url

get_poster_url("/12/11/1211/7876866_1.$.jpg", size=3)   # plakat filmu (fpo)
get_person_photo_url("/27/63/1852763/480929.$.jpg")      # zdjęcie osoby (ppo, dom. size=2)
get_photo_url("/95/09/9509/172208_4.$.jpg", size=1)      # kadr / galeria (fph, dom. size=1)
get_video_stream_url("/path/to/file.mp4")                # strumień wideo (video)
```

---

## Parser znaczników tekstowych (`[person=...]`, `[film=...]`)

Opisy filmów i biografie osób z Filmweb zawierają znaczniki referencyjne typu `[person=361479]Oskar Schindler[/person]` lub `[film=662784]Performer[/film]`.

```python
from pyfilmweb import parse_markup, strip_markup

raw = "[person=361479]Oskar Schindler[/person] w filmie [film=1211]Lista Schindlera[/film]."
parsed = parse_markup(raw)
print(parsed.text)      # "Oskar Schindler w filmie Lista Schindlera."
print(parsed.entities)  # [MarkupEntity(kind='person', id=361479, ...), MarkupEntity(kind='film', id=1211, ...)]

print(strip_markup(raw))  # sam czysty tekst
```

Dla opisu filmu możesz użyć gotowych helperów na `FilmDescription`: `desc.parse_synopsis()`, `desc.plain_synopsis`, `desc.synopsis_entities`.

---

## `client.films` — filmy, seriale, oceny i rankingi

### Metadane, opis, daty i liczniki

#### `get_info(film_id: int) -> FilmInfo`
`GET /title/{film_id}/info` — podstawowe metadane: polski i oryginalny tytuł, rok produkcji, typ (`film`/`serial`), ścieżka i pełny URL plakatu (`poster_url`).
```python
info = client.films.get_info(1211)
print(info.title, info.original_title, info.year, info.poster_url)
```

#### `get_preview(film_id: int) -> dict[str, Any]`
`GET /film/{film_id}/preview` — skrótowy podgląd tytułu używany m.in. w dymkach i listach: **kraj produkcji** (`countries`), **gatunki** (`genres`), **czas trwania w minutach** (`duration`), główna obsada (`mainCast`), reżyserzy (`directors`), krótki opis (`plot`). Zwraca `{}` przy pustej odpowiedzi.
```python
prev = client.films.get_preview(1211)
countries = [c["code"] for c in prev.get("countries", [])]
genres = [g["name"]["text"] for g in prev.get("genres", [])]
print(countries, genres, prev.get("duration"))
```

#### `get_description(film_id: int) -> FilmDescription | None`
`GET /film/{film_id}/description` — główny opis fabuły. Zwraca `None`, gdy film nie ma opisu. Surowy tekst jest w `synopsis`, oczyszczony w `plain_synopsis`, a lista referencji `[person=...]` / `[film=...]` w `synopsis_entities`.
```python
desc = client.films.get_description(1211)
if desc:
    print(desc.plain_synopsis)
    print(desc.synopsis_entities)
```

#### `get_dates(film_id: int) -> FilmDates`
`GET /film/{film_id}/dates` — daty premier (światowa, publiczna światowa, polska, publiczna polska). Każda data udostępnia `as_date -> datetime.date | None`, `country`, `description`, `cinemas_release`.
```python
dates = client.films.get_dates(1211)
if dates.world_release_date:
    print(dates.world_release_date.as_date, dates.world_release_date.country)
```

#### `get_counters(film_id: int) -> FilmCounters`
`GET /film/{film_id}/counters` — liczniki zasobów powiązanych z tytułem (nagrody, nominacje, zdjęcia, plakaty, zwiastuny, odcinki, liczba ról według profesji w `role_counts`). Przydatne np. do sprawdzenia, czy film ma `actors` czy `voices`.
```python
counters = client.films.get_counters(9509)
print(counters.awards, counters.nominations, counters.role_counts)
```

#### `get_box_office(film_id: int) -> BoxOffice | None`
`GET /film/{film_id}/box-office` — budżet produkcji i wpływy kasowe (USA, świat, pozycje w rankingach). Zwraca `None`, gdy brak danych finansowych.
```python
bo = client.films.get_box_office(9509)
if bo:
    print(bo.production_budget, bo.total_usa_gross, bo.total_world_gross)
```

### Oceny (społeczność i krytycy)

#### `get_rating(film_id: int) -> FilmRating`
`GET /film/{film_id}/rating` — średnia ocena społeczności, liczba głosów, liczba „chcę zobaczyć” (`count_want_to_see`) oraz pełny rozkład głosów 1–10 (`vote_distribution`). Przy pustej odpowiedzi zwraca `FilmRating(id=film_id)`.
```python
rating = client.films.get_rating(1211)
print(rating.rate, rating.count, rating.count_want_to_see)
print(rating.vote_distribution)  # {1: ..., ..., 10: ...}
```

#### `get_critics_rating(film_id: int) -> CriticsRating`
`GET /film/{film_id}/critics/rating` — liczba ocen i średnia ocena krytyków. Gdy film nie ma jeszcze ocen krytyków (`null` lub puste body), **zawsze** zwraca `CriticsRating(count=0, rate=None)`.
```python
critics = client.films.get_critics_rating(1211)
print(critics.rate, critics.count)

empty = client.films.get_critics_rating(10117433)
# CriticsRating(count=0, rate=None)
```

#### `get_critics_ids(film_id: int) -> list[int]`
`GET /film/{film_id}/critics` — lista ID użytkowników-krytyków powiązanych z filmem.
```python
critic_ids = client.films.get_critics_ids(9509)
print(f"Krytyków: {len(critic_ids)}, przykładowe ID: {critic_ids[:5]}")
```

> **Uwaga:** `/api/v1` Filmwebu nie udostępnia pojedynczych ocen poszczególnych krytyków ani ich rozkładu 1–10 — jedynie średnią, liczbę ocen (`get_critics_rating`) i listę ID krytyków (`get_critics_ids`).

### Twórcy, obsada i postacie

#### `get_roles(film_id: int, profession: Profession | str = Profession.DIRECTOR) -> list[FilmRole]`
`GET /film/{film_id}/roles/{profession}` — lista osób pełniących daną funkcję (reżyser, scenariusz, zdjęcia, aktorzy, muzyka itd.). Dla filmów animowanych obsada głosowa jest pod `Profession.VOICES`.
```python
from pyfilmweb import Profession

directors = client.films.get_roles(1211, Profession.DIRECTOR)
writers = client.films.get_roles(1211, Profession.SCREENWRITER)
dops = client.films.get_roles(1211, Profession.CINEMATOGRAPHER)
voices = client.films.get_roles(9509, Profession.VOICES)  # animacje
```

#### `get_actor_characters(film_id: int) -> list[dict[str, Any]]`
`GET /film/{film_id}/role/actors/characters` — nazwy postaci powiązane z ID ról z `get_roles(film_id, Profession.ACTORS)`.
```python
characters = client.films.get_actor_characters(1211)
char_by_role = {
    c["role"]: " / ".join(n["name"] for rc in c.get("roleCharacters", []) for n in rc.get("names", []))
    for c in characters
}
for role in client.films.get_roles(1211, Profession.ACTORS)[:3]:
    print(client.persons.get_info(role.person).name, "->", char_by_role.get(role.id, "-"))
```

#### `get_top_roles(film_id: int) -> list[dict[str, Any]]`
`GET /film/{film_id}/top-roles` — główne, najwyżej oceniane role aktorskie w filmie.
```python
top_roles = client.films.get_top_roles(1211)
print(top_roles[:2])
```

### Media, ciekawostki i forum

#### `get_videos(film_id: int) -> list[dict[str, Any]]`
`GET /film/{film_id}/videos` — lista zwiastunów, teaserów i materiałów wideo przypisanych do filmu.
```python
videos = client.films.get_videos(9509)
print(len(videos))
```

#### `get_web_video_sources(video_id: int) -> list[dict[str, Any]]`
`GET /webVideo/{video_id}/sources` — bezpośrednie źródła wideo (MP4 / HLS) na CDN dla konkretnego `video_id`.
```python
sources = client.films.get_web_video_sources(12345)
```

#### `get_photos(film_id: int) -> list[dict[str, Any]]`
`GET /film/{film_id}/photos` — kadry i zdjęcia z galerii filmu (ścieżki zamienisz na URL funkcją `get_photo_url`).
```python
from pyfilmweb import get_photo_url

photos = client.films.get_photos(1211)
if photos:
    print(get_photo_url(photos[0].get("sourcePath"), size=2))
```

#### `get_curiosities(film_id: int) -> list[dict[str, Any]]`
`GET /film/{film_id}/curiosities` — ciekawostki z planu i produkcji filmu.
```python
trivia = client.films.get_curiosities(1211)
print(len(trivia))
```

#### `get_forum_topics(film_path_or_id: str | int) -> list[ForumTopic]`
Parsuje stronę HTML `/film/.../discussion` i zwraca listę wątków (`topic_id`, `title`, `url`). Jeśli podasz `film_id` (`int`, nie `bool`), najpierw pobiera `get_info`, aby zbudować poprawny URL.
```python
topics = client.films.get_forum_topics(1211)
for t in topics[:3]:
    print(f"[{t.topic_id}] {t.title} -> {t.url}")
```

### Seriale

#### `get_serial_seasons(serial_id: int) -> list[dict[str, Any]]`
`GET /serial/{serial_id}/seasons` — lista sezonów serialu.
```python
seasons = client.films.get_serial_seasons(serial_id)
```

#### `get_serial_season_rating(serial_id: int, season_number: int = 1) -> FilmRating`
`GET /serial/{serial_id}/season/{season_number}/rating` — średnia ocena społeczności i rozkład głosów 1–10 dla konkretnego sezonu.
```python
s1 = client.films.get_serial_season_rating(serial_id, season_number=1)
print(s1.rate, s1.count)
```

### Odkrywanie, festiwale i słowniki

#### `get_festivals() -> list[dict[str, Any]]`
`GET /awards/festivals` — słownik festiwali i organizacji przyznających nagrody filmowe.
```python
festivals = client.films.get_festivals()
print(len(festivals))
```

#### `get_cinema_premieres() -> dict[str, list[int]]`
`GET /film/premieres/cinema` — kalendarz premier kinowych: mapa `YYYY-MM-DD -> [film_id, ...]`.
```python
premieres = client.films.get_cinema_premieres()
for day, ids in list(premieres.items())[:3]:
    print(day, ids)
```

#### `get_popular_in_cinema() -> list[int]`
`GET /film/popular/in-cinema` — lista ID filmów aktualnie najpopularniejszych w kinach.
```python
pop_ids = client.films.get_popular_in_cinema()
print(client.films.get_info(pop_ids[0]).title)
```

#### `get_most_anticipated() -> list[MostAnticipatedFilm]`
`GET /ratings/film/most-want-to-see` — ranking tytułów z największą liczbą głosów „chcę zobaczyć”.
```python
for item in client.films.get_most_anticipated()[:5]:
    print(item.id, item.count_want_to_see)
```

#### `get_genres() -> list[Genre]`
`GET /genres` — słownik wszystkich gatunków filmowych w bazie Filmweb.
```python
genres = client.films.get_genres()
print([(g.id, g.name.text if g.name else None) for g in genres[:5]])
```

---

## `client.persons` — osoby i twórcy

#### `get_info(person_id: int) -> PersonInfo`
`GET /person/{person_id}/info` — imię i nazwisko, płeć, zdjęcie profilowe (`photo_url`).
```python
person = client.persons.get_info(1852763)
print(person.name, person.photo_url)
```

#### `get_preview(person_id: int) -> PersonPreview`
`GET /person/{person_id}/preview` — rozszerzone dane biograficzne: data urodzenia/śmierci (`info.birth_date`), miejsce urodzenia (`birthplace.city_name`), główny zawód (`main_profession`), lista znanych filmów (`films_known_for`).
```python
prev = client.persons.get_preview(1852763)
print(prev.main_profession, prev.info.birth_date if prev.info else None)
```

#### `get_biographies(person_id: int) -> list[dict[str, Any]]`
`GET /person/{person_id}/biographies` — pełne biografie (często zawierają znaczniki `[film=...]` / `[person=...]`, które oczyścisz przez `parse_markup`).
```python
from pyfilmweb import parse_markup

bios = client.persons.get_biographies(1852763)
if bios:
    parsed = parse_markup(bios[0].get("description"))
    print(parsed.text[:200], parsed.entities[:3])
```

#### `get_awards(person_id: int) -> list[dict[str, Any]]`
`GET /person/{person_id}/awards` — lista nagród i nominacji osoby.
```python
awards = client.persons.get_awards(1852763)
print(len(awards))
```

#### `get_counters(person_id: int) -> dict[str, Any]`
`GET /person/{person_id}/counters` — liczniki ról, nagród, zdjęć i biografii.
```python
print(client.persons.get_counters(1852763))
```

#### `get_roles(person_id: int, profession: Profession | str = Profession.DIRECTOR) -> list[dict[str, Any]]`
`GET /person/{person_id}/roles/{profession}` — filmografia twórcy w ramach wybranej profesji.
```python
directed = client.persons.get_roles(1852763, Profession.DIRECTOR)
print([r["film"] for r in directed[:5]])
```

#### `get_role_ratings(person_id: int, profession: Profession | str = Profession.DIRECTOR) -> list[PersonRoleRating]`
`GET /person/{person_id}/roles/{profession}/ratings` — oceny i liczba głosów filmów z filmografii osoby w danej profesji.
```python
for rr in client.persons.get_role_ratings(1852763, Profession.DIRECTOR):
    print(f"Film {rr.film}: {rr.rate:.2f}/10 ({rr.count} głosów)")
```

---

## `client.cinema` — kina i repertuar

Parametr `on_date: date | str | None = None` przyjmuje obiekt `datetime.date` lub string `YYYY-MM-DD`; przy `None` używana jest dzisiejsza data.

#### `get_nearby_geoip() -> list[NearbyCinema]`
`GET /geoip/cinema` — lista najbliższych kin wykrytych na podstawie IP klienta (z `id`, `city`, `distance`).
```python
nearby = client.cinema.get_nearby_geoip()
city_id = nearby[0].city if nearby else 28  # 28 = Warszawa
```

#### `get_in_city(city_id: int) -> list[CinemaSummary]`
`GET /city/{city_id}/cinemas` — lista kin w danym mieście (np. Warszawa = `28`, Kraków = `2`).
```python
for cinema in client.cinema.get_in_city(28)[:5]:
    print(cinema.id, cinema.name, cinema.multiplex)
```

#### `get_info(cinema_id: int) -> CinemaInfo`
`GET /cinema/{cinema_id}/info` — szczegóły kina: nazwa, miasto, ulica i współrzędne geograficzne (`lat`, `lon`).
```python
c = client.cinema.get_info(55)  # Kinoteka
print(c.name, c.city, c.street, c.lat, c.lon)
```

#### `get_seances(cinema_id: int, on_date: date | str | None = None) -> list[Seance]`
`GET /cinema/{cinema_id}/seances?date=...` — pełny repertuar kina na wybrany dzień (ID filmu, godziny, napisy, dubbing).
```python
from datetime import date

for s in client.cinema.get_seances(55, on_date=date.today())[:5]:
    print(s.film, s.hours, s.subtitles)
```

#### `get_film_cinemas_in_city(film_id: int, city_id: int) -> dict[str, Any]`
`GET /film/{film_id}/cinemas/city/{city_id}` — lista kin w mieście grających dany film wraz z dostępnymi datami.
```python
showing = client.cinema.get_film_cinemas_in_city(film_id, city_id=28)
print(len(showing.get("cinemas", [])))
```

#### `get_film_seances(film_id: int, cinema_id: int, on_date: date | str | None = None) -> list[Seance]`
`GET /film/{film_id}/cinemas/{cinema_id}/seances?date=...` — dokładne godziny seansów danego filmu w konkretnym kinie wraz z linkami do zakupu biletów (`order_links`).
```python
for s in client.cinema.get_film_seances(film_id, cinema_id=556, on_date=date.today()):
    print(s.hours, s.order_links)
```

---

## `client.vod` — platformy i oferty VOD

#### `get_providers(country_code: str = "PL") -> list[VodProvider]`
`GET /vod/providers/list?countryCode=...` — słownik obsługiwanych platform VOD w kraju (ID, nazwa wyświetlana, czy promowana).
```python
providers = {p.id: p.display_name for p in client.vod.get_providers("PL")}
print(len(providers), providers.get(2))
```

#### `get_film_offers(film_id: int) -> list[VodOffer]`
`GET /vod/film/{film_id}/providers/list` — lista platform, na których dostępny jest film, z bezpośrednimi linkami i opcjami cenowymi (`payments` → `price_pln`, `rent`, `buy`, `subscription`).
```python
for offer in client.vod.get_film_offers(9509)[:3]:
    prices = [p.price_pln for p in offer.payments if p.price_pln is not None]
    print(offer.vod_provider, offer.link, prices)
```

#### `get_top(date_from: date | str, date_until: date | str, country_code: str = "PL") -> list[VodTopItem]`
`GET /vod/top?from=...&until=...&countryCode=...` — najpopularniejsze / najbardziej oczekiwane tytuły VOD w podanym przedziale dat.
```python
from datetime import date, timedelta

today = date.today()
top = client.vod.get_top(today - timedelta(days=30), today)
print([(item.film, item.count_want_to_see) for item in top[:5]])
```

#### `get_original_releases(item_type=VodItemType.FILM, date_from=None, date_until=None, country="PL") -> list[VodOriginalRelease]`
`GET /vod/originals/releases?type=...&country=...&from=...&until=...` — kalendarz premier własnych platform VOD (np. Netflix Originals).
```python
from datetime import date, timedelta
from pyfilmweb import VodItemType

today = date.today()
originals = client.vod.get_original_releases(
    VodItemType.FILM,
    date_from=today - timedelta(days=30),
    date_until=today,
)
print(len(originals))
```

---

## `client.tv` — kanały i program telewizyjny

#### `get_channels() -> list[TvChannel]`
`GET /channels` — lista wszystkich kanałów telewizyjnych w bazie Filmweb.
```python
channels = client.tv.get_channels()
print(len(channels), channels[0].id, channels[0].name)
```

#### `get_popular_channels() -> list[TvChannel]`
`GET /popular-channels` — lista najpopularniejszych kanałów TV.
```python
popular = client.tv.get_popular_channels()
print([c.name for c in popular[:10]])
```

#### `get_guide(channel_id: int, on_date: date | str | None = None) -> list[TvProgram]`
`GET /channels/{channel_id}/tv-guide?date=...` — pełna ramówka kanału na dany dzień (`title`, `zoned_start_time`, `duration`, opcjonalnie `film`/`serial`, `rate`).
```python
from datetime import date

for prog in client.tv.get_guide(1, on_date=date.today())[:5]:
    t = prog.zoned_start_time.strftime("%H:%M") if prog.zoned_start_time else "--:--"
    print(f"[{t}] {prog.title} ({prog.duration} min)")
```

---

## `client.search` — wyszukiwarka

#### `all(query: str, page: int = 1) -> SearchResponse`
`GET /search?query=...&page=...` — wyszukiwanie globalne we wszystkich kategoriach (z licznikami `search_counts` i wynikami `search_hits`; każdy wynik ma `display_title`).
```python
res = client.search.all("shrek", page=1)
print([(c.type, c.count) for c in res.search_counts])
for hit in res.search_hits[:3]:
    print(hit.type, hit.id, hit.display_title)
```

#### `live(query: str) -> dict[str, Any]`
`GET /live/search?query=...` — szybkie podpowiedzi (autocomplete) z główną obsadą.
```python
suggestions = client.search.live("diuna")
```

#### `films(query: str, page: int = 1) -> dict[str, Any]`
`GET /films/search?query=...&page=...` — wyszukiwanie ograniczone wyłącznie do filmów.
```python
films = client.search.films("shrek", page=1)
```

#### `serials(query: str, page: int = 1) -> dict[str, Any]`
`GET /serials/search?query=...&page=...` — wyszukiwanie ograniczone wyłącznie do seriali.
```python
serials = client.search.serials("breaking bad", page=1)
```

#### `persons(query: str, page: int = 1) -> dict[str, Any]`
`GET /persons/search?query=...&page=...` — wyszukiwanie osób (aktorów, reżyserów, członków ekipy).
```python
people = client.search.persons("spielberg", page=1)
```

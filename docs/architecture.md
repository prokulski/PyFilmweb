# Architektura

Projekt rozdziela warstwę konfiguracji, transportu HTTP, parsowania HTML, modeli danych i serwisów domenowych. Każda domena występuje w wariancie synchronicznym i asynchronicznym, dzieląc ten sam zestaw modeli, wyjątków, helperów walidacji i stałych.

## Struktura katalogów

```text
FilmWebAPI/
├── pyproject.toml              # Konfiguracja pakietu (hatchling), zależności, ruff, pytest
├── README.md                   # Wprowadzenie i szybki start
├── docs/                       # Dokumentacja techniczna
│   ├── architecture.md
│   ├── api-reference/          # Indeks API w stylu pandas/scikit-learn (per domena, metoda i model)
│   │   ├── index.md
│   │   ├── client.md
│   │   ├── helpers.md
│   │   ├── models/
│   │   └── {films,persons,cinema,vod,tv,search}/
│   ├── packaging.md
│   └── examples.md
├── src/pyfilmweb/
│   ├── __init__.py             # Publiczny eksport klas, modeli, helperów i wyjątków
│   ├── config.py               # ClientConfig (dataclass), Profession, VodItemType, CDN_REPOS
│   ├── exceptions.py           # Hierarchia wyjątków domenowych
│   ├── cdn.py                  # Budowanie URL-i do fwcdn.pl
│   ├── transport.py            # SyncTransport i AsyncTransport (httpx)
│   ├── client.py               # Fasady FilmwebClient i AsyncFilmwebClient
│   ├── parsers/
│   │   ├── __init__.py
│   │   └── forum.py            # Parser HTML wątków forum (stdlib html.parser)
│   ├── models/
│   │   ├── __init__.py
│   │   ├── base.py             # FilmwebModel i parse_date_int
│   │   ├── film.py             # Filmy, oceny, daty, role, box office, forum
│   │   ├── person.py           # Osoby i oceny filmografii
│   │   ├── cinema.py           # Kina i seanse
│   │   ├── vod.py              # Platformy i oferty VOD
│   │   ├── tv.py               # Kanały i program TV
│   │   └── search.py           # Wyszukiwarka i gatunki
│   └── services/
│       ├── __init__.py
│       ├── _common.py          # Wspólne helpery walidacji (as_model, as_model_list, ...)
│       ├── films.py            # FilmsService / AsyncFilmsService
│       ├── persons.py          # PersonsService / AsyncPersonsService
│       ├── cinema.py           # CinemaService / AsyncCinemaService
│       ├── vod.py              # VodService / AsyncVodService
│       ├── tv.py               # TvService / AsyncTvService
│       └── search.py           # SearchService / AsyncSearchService
├── examples/                   # Skrypty demonstracyjne
│   ├── demo.py
│   ├── demo_cinema_vod.py
│   └── demo_async.py
└── tests/
    └── test_pyfilmweb.py         # Testy jednostkowe z httpx.MockTransport
```

## Przepływ wywołania

```mermaid
flowchart LR
    U["Kod użytkownika"] --> C["FilmwebClient / AsyncFilmwebClient"]
    C --> S["Serwis domenowy (np. films, vod)"]
    S --> T["SyncTransport / AsyncTransport (httpx)"]
    T --> API["filmweb.pl/api/v1 (JSON)"]
    T --> WEB["filmweb.pl (HTML forum)"]
    API --> M["Modele Pydantic v2"]
    WEB --> P["parsers.forum (html.parser)"]
    P --> M
    M --> U
```

## Decyzje projektowe

### `dataclass` vs `pydantic` v2

- **`@dataclass(frozen=True, slots=True)`** służy do konfiguracji klienta ([`ClientConfig`](../src/pyfilmweb/config.py)). Konfiguracja jest mała, nie wymaga parsowania JSON-a ani aliasów pól, a `__post_init__` sprawdza zakresy wartości (`timeout > 0`, `max_retries >= 0`, `retry_backoff >= 0`).
- **`pydantic.BaseModel`** ([`FilmwebModel`](../src/pyfilmweb/models/base.py)) stoi na granicy I/O (odpowiedzi z nieoficjalnego API):
  - `alias_generator=to_camel` + `populate_by_name=True`: automatyczne mapowanie `camelCase` → `snake_case`, przy jednoczesnej możliwości tworzenia modeli w Pythonie po nazwach `snake_case`.
  - `extra="ignore"`: nowe pola dodane przez Filmweb nie powodują błędów walidacji.
  - `frozen=True`: niemutowalne obiekty domenowe.
  - Jawne aliasy w miejscach niespójnego nazewnictwa w API: `countVote1`–`countVote10`, `totalUSAGross`, `usaposition`.
  - `AliasChoices` w `CinemaInfo` dla współrzędnych (`lat`/`latitude`, `lon`/`longitude`).
  - `@computed_field` dla URL-i CDN (`poster_url`, `photo_url`), dzięki czemu trafiają również do `model_dump()` / `model_dump_json()`.

### Kompozycja zamiast monolitycznej klasy

Każdy obszar API jest osobnym serwisem (`client.films`, `client.persons`, `client.cinema`, `client.vod`, `client.tv`, `client.search`). Taka struktura:

- utrzymuje moduły krótkimi i spójnymi,
- pozwala współdzielić logikę walidacji modeli (`services/_common.py`) i normalizacji dat (`transport.normalize_date`),
- ułatwia testy jednostkowe i przyszłe rozszerzenia pojedynczych domen.

### Transport HTTP (`httpx`)

`SyncTransport` i `AsyncTransport` ([`transport.py`](../src/pyfilmweb/transport.py)) zapewniają:

- **Keep-alive / connection pooling**: współdzielona sesja `httpx.Client` / `httpx.AsyncClient` zamykana w `with` / `async with` (lub ręcznie przez `close()` / `aclose()`).
- **Wstrzykiwanie klienta HTTP**: parametr `http_client=` w konstruktorach `FilmwebClient` i `AsyncFilmwebClient` pozwala przekazać własną konfigurację proxy, limitów połączeń lub `httpx.MockTransport` w testach. W takim przypadku flaga `_owns_client=False` sprawia, że `close()` / `aclose()` nie zamyka zewnętrznego klienta.
- **Retry i backoff**: automatyczne ponowienia dla kodów `429`, `500`, `502`, `503`, `504` oraz `httpx.TransportError`. Jeśli serwer zwróci nagłówek `Retry-After` (liczba sekund), ma on pierwszeństwo przed `retry_backoff * 2**attempt`.
- **Bezpieczne parsowanie pustego body**: pusta odpowiedź lub whitespace zwraca `None` (np. `GET /api/v1/film/{id}/critics/rating` dla filmów bez ocen krytyków); uszkodzony JSON rzuca `FilmwebResponseError`.

### Parser HTML forum

Endpoint JSON dla dyskusji filmu nie jest dostępny, dlatego `get_forum_topics` pobiera stronę HTML `/film/.../discussion` i parsuje ją w [`parsers/forum.py`](../src/pyfilmweb/parsers/forum.py) za pomocą stdlib `html.parser.HTMLParser`:

- niezależny od kolejności atrybutów `class` i `href`,
- obsługuje wieloliniowe znaczniki `<a>` i zagnieżdżone tagi (np. `<span>`),
- dekoduje encje nazwane i numeryczne (`html.unescape`).

## Jak dodać nowy endpoint

1. **Sprawdź realny payload** JSON z Filmweb API (nie zgaduj nazw pól ani wielkości liter).
2. Jeśli odpowiedź ma stabilną strukturę, **dodaj model** dziedziczący po `FilmwebModel` w odpowiednim pliku w `src/pyfilmweb/models/` i wyeksportuj go w `models/__init__.py` oraz `pyfilmweb/__init__.py`.
3. **Dodaj metody** w obu klasach serwisu (sync i async) w `src/pyfilmweb/services/<domena>.py`, korzystając z `as_model`, `as_optional_model` lub `as_model_list`.
4. **Dopisz test** w `tests/test_pyfilmweb.py` z użyciem `httpx.MockTransport` (w tym przypadek pustej odpowiedzi / `null`, jeśli endpoint może ją zwrócić).
5. Uruchom `uv run ruff check . && uv run pytest -v`.

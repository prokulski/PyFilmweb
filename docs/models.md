# Modele danych (Pydantic v2)

Wszystkie modele dziedziczą po [`FilmwebModel`](../src/pyfilmweb/models/base.py):

```python
ConfigDict(
    alias_generator=to_camel,
    populate_by_name=True,
    extra="ignore",
    frozen=True,
)
```

Konsekwencje praktyczne:
- Pola z API w `camelCase` mapują się automatycznie na `snake_case`.
- Modele są niemutowalne (`frozen=True`).
- Dodatkowe, nieznane pola z API są bezpiecznie ignorowane (`extra="ignore"`).
- Do serializacji używaj standardowych `model.model_dump()` oraz `model.model_dump_json()`.
- Pomocnicza funkcja `parse_date_int(value: int | None) -> date | None` konwertuje daty Filmweb typu `YYYYMMDD` (np. `20010422`) na `datetime.date` (lub `None` dla wartości niepoprawnych).

---

## Filmy i oceny (`pyfilmweb.models.film`)

### `FilmInfo`

| Pole / właściwość | Typ | Domyślnie / alias |
|---|---|---|
| `id` | `int` | wymagane |
| `title` | `str \| None` | `None` |
| `original_title` | `str \| None` | `None` (`originalTitle`) |
| `year` | `int \| None` | `None` |
| `type` | `str \| None` | `None` |
| `sub_type` | `str \| None` | `None` (`subType`) |
| `poster_path` | `str \| None` | `None` (`posterPath`) |
| `poster_url` (`@computed_field`) | `str \| None` | `get_poster_url(poster_path, size=3)` |

### `FilmDescription`

| Pole / właściwość | Typ | Domyślnie |
|---|---|---|
| `id` | `int \| None` | `None` |
| `synopsis` | `str \| None` | `None` (surowy tekst ze znacznikami Filmweb) |
| `plain_synopsis` (`@property`) | `str \| None` | Tekst oczyszczony ze znaczników `[typ=id]...[/typ]` |
| `synopsis_entities` (`@property`) | `list[MarkupEntity]` | Lista referencji znalezionych w `synopsis` |
| `parse_synopsis()` | `ParsedText` | Zwraca jednocześnie `text` i `entities` |

### `MarkupEntity` i `ParsedText` (`pyfilmweb.models.base`)

- `MarkupEntity`: `kind: str` (np. `"person"`, `"film"`), `id: int`, `label: str`.
- `ParsedText`: `text: str = ""`, `entities: list[MarkupEntity] = []`.

### `CriticsRating`

| Pole | Typ | Domyślnie |
|---|---|---|
| `count` | `int` | `0` |
| `rate` | `float \| None` | `None` |

Gdy Filmweb zwróci `null` lub pustą odpowiedź, `get_critics_rating()` zwraca `CriticsRating(count=0, rate=None)`.

### `FilmRating`

| Pole / właściwość | Typ | Domyślnie / alias |
|---|---|---|
| `id` | `int \| None` | `None` |
| `count` | `int` | `0` |
| `rate` | `float \| None` | `None` |
| `count_want_to_see` | `int` | `0` (`countWantToSee`) |
| `count_vote1` … `count_vote10` | `int` | `0` (jawne aliasy `countVote1` … `countVote10`) |
| `vote_distribution` (`@property`) | `dict[int, int]` | Słownik `{1: count_vote1, ..., 10: count_vote10}` |

### `ReleaseDate` i `FilmDates`

`ReleaseDate`: `date_int: int | None`, `country: str | None`, `description: str | None`, `cinemas_release: bool | None`, właściwość `as_date -> date | None`.

`FilmDates`: `world_release_date`, `world_public_release_date`, `polish_release_date`, `polish_public_release_date` (wszystkie `ReleaseDate | None`).

### `FilmCounters`

`awards`, `nominations`, `photos`, `relateds`, `episodes`, `posters`, `videos` (domyślnie `0`), `role_counts: dict[str, int]` (domyślnie `{}`), `new: bool = False`.

### `FilmRole`

`id: int`, `person: int`, `profession: str | None = None`, `film_entity_name: str | None = None`, `position: int | None = None`, `attributes: int | None = None`, `polish_dubbing: bool | None = None`.

### `BoxOffice`

| Pole | Typ | Alias JSON |
|---|---|---|
| `production_budget` | `int \| None` | `productionBudget` |
| `total_usa_gross` | `int \| None` | `totalUSAGross` (jawny alias) |
| `total_world_gross` | `int \| None` | `totalWorldGross` |
| `still_grossing` | `bool \| None` | `stillGrossing` |
| `world_position` | `int \| None` | `worldPosition` |
| `international_position` | `int \| None` | `internationalPosition` |
| `budget_position` | `int \| None` | `budgetPosition` |
| `usa_position` | `int \| None` | `usaposition` (jawny alias) |

### `MostAnticipatedFilm`

`id: int`, `count_want_to_see: int = 0`.

### `ForumTopic`

`topic_id: int`, `title: str`, `url: str`.

---

## Osoby (`pyfilmweb.models.person`)

### `PersonPoster`

`path: str | None = None`, `origin: str | None = None`, `author: str | None = None`.

### `PersonInfo`

`id: int`, `name: str | None = None`, `poster: PersonPoster | None = None`, `sex: int | None = None`, `can_vote: bool | None = None`, `can_have_forum: bool | None = None`, `@computed_field photo_url -> str | None` (`size=2`).

### `PersonPreviewInfo` i `Birthplace`

- `PersonPreviewInfo`: `birth_date_int: int | None`, `death_date_int: int | None`, `new: bool | None`, właściwości `birth_date -> date | None`, `death_date -> date | None`.
- `Birthplace`: `country: int | None = None`, `city_name: str | None = None`.

### `PersonPreview`

`id: int`, `name: str | None = None`, `sex: int | None = None`, `info: PersonPreviewInfo | None = None`, `birthplace: Birthplace | None = None`, `films_known_for: list[int] = []`, `main_profession: str | None = None`, `poster: PersonPoster | None = None`, `@computed_field photo_url -> str | None` (`size=2`).

### `PersonRoleRating`

`id: int`, `film: int`, `count: int = 0`, `rate: float | None = None`, `entity_name: str | None = None`.

---

## Kina i seanse (`pyfilmweb.models.cinema`)

- `NearbyCinema`: `id: int`, `city: int`, `distance: float | None = None`, `iso_code: str | None = None`.
- `CinemaSummary`: `id: int`, `name: str`, `latitude: float | None = None`, `longitude: float | None = None`, `multiplex: str | None = None`.
- `CinemaInfo`: `name: str`, `city: str | None = None`, `street: str | None = None`, `city_id: int | None = None`, `lat: float | None` (`AliasChoices("lat", "latitude")`), `lon: float | None` (`AliasChoices("lon", "longitude")`).
- `Seance`: `film: int | None = None`, `date: str | None = None`, `hours: str | None = None`, `subtitles: str | None = None`, `dubbing: str | None = None`, `order_links: dict[str, str] = {}`.

---

## VOD (`pyfilmweb.models.vod`)

- `VodProvider`: `id: int`, `name: str`, `display_name: str`, `path: str | None`, `order: int | None`, `promoted: bool = False`, `link: str | None`, `abonaments: str | None`, `has_films: bool = False`, `has_serials: bool = False`, `has_tvshows: bool = False`, `original_producer: bool = False`, `distributor: int | None`, `country_code: str | None`, `ranking_name: str | None`.
- `VodPayment`: `film_vod: int | None`, `access_type: int | None`, `currency: int | None`, `price: int | None` (w groszach), `buy: bool = False`, `rent: bool = False`, `free: bool = False`, `subscription: bool = False`, `internet_tv: bool = False`, właściwość `price_pln -> float | None` (`price / 100`).
- `VodOffer`: `id: int`, `vod_provider: int`, `film: int | None`, `start: datetime | None`, `end: datetime | None`, `link: str | None`, `external_id: str | None`, `status: int | None`, `payments: list[VodPayment] = []`, `start_set_manually: bool = False`.
- `VodTopItem`: `film: int`, `start: datetime | None`, `incomplete_date: int | None`, `count_want_to_see: int = 0`.
- `VodOriginalRelease`: `film: int`, `incomplete_date: int | None`, `country: str | None`, `count_want_to_see: int = 0`.

---

## Program TV (`pyfilmweb.models.tv`)

- `TvChannel`: `id: int`, `name: str`, `alternative_name: str | None = None`, `logo: str | None = None`, `start_day_hour: int | None = None`.
- `TvProgram`: `channel: int | None`, `title: str`, `description: str | None`, `notes: str | None`, `duration: int | None`, `zoned_start_time: datetime | None`, `type: int | None`, `film: int | None`, `serial: int | None`, `rate: float | None`.

---

## Wyszukiwarka i gatunki (`pyfilmweb.models.search`)

- `SearchCount`: `type: str`, `count: int`.
- `CastMemberRef`: `id: int`, `name: str`.
- `SearchHit`: `id: int`, `type: str`, `matched_title: str | None = None`, `matched_name: str | None = None`, `matched_lang: str | None = None`, `film_main_cast: list[CastMemberRef] = []`, właściwość `display_title -> str | None` (`matched_title or matched_name`).
- `SearchResponse`: `search_counts: list[SearchCount] = []`, `search_hits: list[SearchHit] = []`.
- `GenreName`: `text: str`.
- `Genre`: `id: int`, `name: GenreName | None = None`, `name_key: str | None = None`.

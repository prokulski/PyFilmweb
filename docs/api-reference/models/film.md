[API Reference](../index.md) / [models](index.md) / **film**

# Filmy, oceny i forum

Modele odpowiedzi dla `client.films`.

## Modele w tym module

| Model | Opis |
|---|---|
| [`FilmInfo`](#filminfo) | Podstawowe metadane filmu lub serialu (`/title/{id}/info`). |
| [`FilmDescription`](#filmdescription) | Opis fabuły (`/film/{id}/description`) z helperami czyszczenia znaczników. |
| [`FilmRating`](#filmrating) | Ocena społeczności i rozkład głosów 1–10 (`/film/{id}/rating`). |
| [`CriticsRating`](#criticsrating) | Zagregowana ocena i liczba ocen krytyków (`/film/{id}/critics/rating`). |
| [`ReleaseDate`](#releasedate) | Pojedyncza data premiery w `FilmDates`. |
| [`FilmDates`](#filmdates) | Daty premier filmu (`/film/{id}/dates`). |
| [`FilmCounters`](#filmcounters) | Liczniki nagród, zdjęć, plakatów, wideo i ról (`/film/{id}/counters`). |
| [`FilmRole`](#filmrole) | Pojedyncza rola osoby w filmie (`/film/{id}/roles/{profession}`). |
| [`BoxOffice`](#boxoffice) | Budżet produkcji i wpływy kasowe (`/film/{id}/box-office`). |
| [`MostAnticipatedFilm`](#mostanticipatedfilm) | Pozycja w rankingu najbardziej oczekiwanych filmów. |
| [`ForumTopic`](#forumtopic) | Wątek dyskusji z forum filmu sparsowany z HTML. |

## `FilmInfo`

Podstawowe metadane filmu lub serialu (`/title/{id}/info`).

| Pole | Typ | Alias JSON | Domyślnie |
|---|---|---|---|
| `id` | `int` | auto (camelCase) | *wymagane* |
| `title` | `str \| None` | auto (camelCase) | `None` |
| `original_title` | `str \| None` | `originalTitle` | `None` |
| `year` | `int \| None` | auto (camelCase) | `None` |
| `type` | `str \| None` | auto (camelCase) | `None` |
| `sub_type` | `str \| None` | `subType` | `None` |
| `poster_path` | `str \| None` | `posterPath` | `None` |

**Właściwości i metody pochodne:**

- `poster_url` — `str | None` (`@computed_field`) — pełny URL plakatu w CDN (`size=3`).

## `FilmDescription`

Opis fabuły (`/film/{id}/description`) z helperami czyszczenia znaczników.

| Pole | Typ | Alias JSON | Domyślnie |
|---|---|---|---|
| `id` | `int \| None` | auto (camelCase) | `None` |
| `synopsis` | `str \| None` | auto (camelCase) | `None` |

**Właściwości i metody pochodne:**

- `plain_synopsis` — `str | None` (`@property`) — opis bez znaczników `[typ=id]...[/typ]`.
- `synopsis_entities` — `list[MarkupEntity]` (`@property`) — lista referencji z opisu.
- `parse_synopsis()` — `ParsedText` — zwraca jednocześnie `text` i `entities`.

## `FilmRating`

Ocena społeczności i rozkład głosów 1–10 (`/film/{id}/rating`).

| Pole | Typ | Alias JSON | Domyślnie |
|---|---|---|---|
| `id` | `int \| None` | auto (camelCase) | `None` |
| `count` | `int` | auto (camelCase) | `0` |
| `rate` | `float \| None` | auto (camelCase) | `None` |
| `count_want_to_see` | `int` | `countWantToSee` | `0` |
| `count_vote1` | `int` | `countVote1` | `0` |
| `count_vote2` | `int` | `countVote2` | `0` |
| `count_vote3` | `int` | `countVote3` | `0` |
| `count_vote4` | `int` | `countVote4` | `0` |
| `count_vote5` | `int` | `countVote5` | `0` |
| `count_vote6` | `int` | `countVote6` | `0` |
| `count_vote7` | `int` | `countVote7` | `0` |
| `count_vote8` | `int` | `countVote8` | `0` |
| `count_vote9` | `int` | `countVote9` | `0` |
| `count_vote10` | `int` | `countVote10` | `0` |

**Właściwości i metody pochodne:**

- `vote_distribution` — `dict[int, int]` (`@property`) — mapa `{1: count_vote1, ..., 10: count_vote10}`.

## `CriticsRating`

Zagregowana ocena i liczba ocen krytyków (`/film/{id}/critics/rating`).

| Pole | Typ | Alias JSON | Domyślnie |
|---|---|---|---|
| `count` | `int` | auto (camelCase) | `0` |
| `rate` | `float \| None` | auto (camelCase) | `None` |

## `ReleaseDate`

Pojedyncza data premiery w `FilmDates`.

| Pole | Typ | Alias JSON | Domyślnie |
|---|---|---|---|
| `date_int` | `int \| None` | `dateInt` | `None` |
| `country` | `str \| None` | auto (camelCase) | `None` |
| `description` | `str \| None` | auto (camelCase) | `None` |
| `cinemas_release` | `bool \| None` | `cinemasRelease` | `None` |

**Właściwości i metody pochodne:**

- `as_date` — `datetime.date | None` (`@property`) — sparsowana data z `date_int`.

## `FilmDates`

Daty premier filmu (`/film/{id}/dates`).

| Pole | Typ | Alias JSON | Domyślnie |
|---|---|---|---|
| `world_release_date` | `ReleaseDate \| None` | `worldReleaseDate` | `None` |
| `world_public_release_date` | `ReleaseDate \| None` | `worldPublicReleaseDate` | `None` |
| `polish_release_date` | `ReleaseDate \| None` | `polishReleaseDate` | `None` |
| `polish_public_release_date` | `ReleaseDate \| None` | `polishPublicReleaseDate` | `None` |

## `FilmCounters`

Liczniki nagród, zdjęć, plakatów, wideo i ról (`/film/{id}/counters`).

| Pole | Typ | Alias JSON | Domyślnie |
|---|---|---|---|
| `awards` | `int` | auto (camelCase) | `0` |
| `nominations` | `int` | auto (camelCase) | `0` |
| `photos` | `int` | auto (camelCase) | `0` |
| `relateds` | `int` | auto (camelCase) | `0` |
| `episodes` | `int` | auto (camelCase) | `0` |
| `posters` | `int` | auto (camelCase) | `0` |
| `videos` | `int` | auto (camelCase) | `0` |
| `role_counts` | `dict[str, int]` | `roleCounts` | `dict()` |
| `new` | `bool` | auto (camelCase) | `False` |

## `FilmRole`

Pojedyncza rola osoby w filmie (`/film/{id}/roles/{profession}`).

| Pole | Typ | Alias JSON | Domyślnie |
|---|---|---|---|
| `id` | `int` | auto (camelCase) | *wymagane* |
| `person` | `int` | auto (camelCase) | *wymagane* |
| `profession` | `str \| None` | auto (camelCase) | `None` |
| `film_entity_name` | `str \| None` | `filmEntityName` | `None` |
| `position` | `int \| None` | auto (camelCase) | `None` |
| `attributes` | `int \| None` | auto (camelCase) | `None` |
| `polish_dubbing` | `bool \| None` | `polishDubbing` | `None` |

## `BoxOffice`

Budżet produkcji i wpływy kasowe (`/film/{id}/box-office`).

| Pole | Typ | Alias JSON | Domyślnie |
|---|---|---|---|
| `production_budget` | `int \| None` | `productionBudget` | `None` |
| `total_usa_gross` | `int \| None` | `totalUSAGross` | `None` |
| `total_world_gross` | `int \| None` | `totalWorldGross` | `None` |
| `still_grossing` | `bool \| None` | `stillGrossing` | `None` |
| `world_position` | `int \| None` | `worldPosition` | `None` |
| `international_position` | `int \| None` | `internationalPosition` | `None` |
| `budget_position` | `int \| None` | `budgetPosition` | `None` |
| `usa_position` | `int \| None` | `usaposition` | `None` |

## `MostAnticipatedFilm`

Pozycja w rankingu najbardziej oczekiwanych filmów.

| Pole | Typ | Alias JSON | Domyślnie |
|---|---|---|---|
| `id` | `int` | auto (camelCase) | *wymagane* |
| `count_want_to_see` | `int` | `countWantToSee` | `0` |

## `ForumTopic`

Wątek dyskusji z forum filmu sparsowany z HTML.

| Pole | Typ | Alias JSON | Domyślnie |
|---|---|---|---|
| `topic_id` | `int` | `topicId` | *wymagane* |
| `title` | `str` | auto (camelCase) | *wymagane* |
| `url` | `str` | auto (camelCase) | *wymagane* |

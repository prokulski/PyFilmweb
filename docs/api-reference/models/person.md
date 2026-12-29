[API Reference](../index.md) / [models](index.md) / **person**

# Osoby i twórcy

Modele odpowiedzi dla `client.persons`.

## Modele w tym module

| Model | Opis |
|---|---|
| [`PersonPoster`](#personposter) | Zdjęcie profilowe osoby (ścieżka CDN, źródło, autor). |
| [`PersonInfo`](#personinfo) | Podstawowe dane osoby (`/person/{id}/info`). |
| [`PersonPreviewInfo`](#personpreviewinfo) | Sekcja `info` z datą urodzenia i śmierci. |
| [`Birthplace`](#birthplace) | Miejsce urodzenia osoby. |
| [`PersonPreview`](#personpreview) | Rozszerzony podgląd osoby (`/person/{id}/preview`). |
| [`PersonRoleRating`](#personrolerating) | Ocena filmu w filmografii twórcy (`/person/{id}/roles/{profession}/ratings`). |

## `PersonPoster`

Zdjęcie profilowe osoby (ścieżka CDN, źródło, autor).

| Pole | Typ | Alias JSON | Domyślnie |
|---|---|---|---|
| `path` | `str \| None` | auto (camelCase) | `None` |
| `origin` | `str \| None` | auto (camelCase) | `None` |
| `author` | `str \| None` | auto (camelCase) | `None` |

## `PersonInfo`

Podstawowe dane osoby (`/person/{id}/info`).

| Pole | Typ | Alias JSON | Domyślnie |
|---|---|---|---|
| `id` | `int` | auto (camelCase) | *wymagane* |
| `name` | `str \| None` | auto (camelCase) | `None` |
| `poster` | `PersonPoster \| None` | auto (camelCase) | `None` |
| `sex` | `int \| None` | auto (camelCase) | `None` |
| `can_vote` | `bool \| None` | `canVote` | `None` |
| `can_have_forum` | `bool \| None` | `canHaveForum` | `None` |

**Właściwości i metody pochodne:**

- `photo_url` — `str | None` (`@computed_field`) — pełny URL zdjęcia (`size=2`).

## `PersonPreviewInfo`

Sekcja `info` z datą urodzenia i śmierci.

| Pole | Typ | Alias JSON | Domyślnie |
|---|---|---|---|
| `birth_date_int` | `int \| None` | `birthDateInt` | `None` |
| `death_date_int` | `int \| None` | `deathDateInt` | `None` |
| `new` | `bool \| None` | auto (camelCase) | `None` |

**Właściwości i metody pochodne:**

- `birth_date` — `datetime.date | None` (`@property`) — sparsowana data urodzenia.
- `death_date` — `datetime.date | None` (`@property`) — sparsowana data śmierci.

## `Birthplace`

Miejsce urodzenia osoby.

| Pole | Typ | Alias JSON | Domyślnie |
|---|---|---|---|
| `country` | `int \| None` | auto (camelCase) | `None` |
| `city_name` | `str \| None` | `cityName` | `None` |

## `PersonPreview`

Rozszerzony podgląd osoby (`/person/{id}/preview`).

| Pole | Typ | Alias JSON | Domyślnie |
|---|---|---|---|
| `id` | `int` | auto (camelCase) | *wymagane* |
| `name` | `str \| None` | auto (camelCase) | `None` |
| `sex` | `int \| None` | auto (camelCase) | `None` |
| `info` | `PersonPreviewInfo \| None` | auto (camelCase) | `None` |
| `birthplace` | `Birthplace \| None` | auto (camelCase) | `None` |
| `films_known_for` | `list[int]` | `filmsKnownFor` | `list()` |
| `main_profession` | `str \| None` | `mainProfession` | `None` |
| `poster` | `PersonPoster \| None` | auto (camelCase) | `None` |

**Właściwości i metody pochodne:**

- `photo_url` — `str | None` (`@computed_field`) — pełny URL zdjęcia (`size=2`).

## `PersonRoleRating`

Ocena filmu w filmografii twórcy (`/person/{id}/roles/{profession}/ratings`).

| Pole | Typ | Alias JSON | Domyślnie |
|---|---|---|---|
| `id` | `int` | auto (camelCase) | *wymagane* |
| `film` | `int` | auto (camelCase) | *wymagane* |
| `count` | `int` | auto (camelCase) | `0` |
| `rate` | `float \| None` | auto (camelCase) | `None` |
| `entity_name` | `str \| None` | `entityName` | `None` |

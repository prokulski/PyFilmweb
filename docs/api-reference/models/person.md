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
| [`PersonBiography`](#personbiography) | Biografia osoby (`/person/{id}/biographies`). |
| [`AwardCategory`](#awardcategory) | Kategoria nagrody. |
| [`AwardRef`](#awardref) | Statuetka / nazwa nagrody. |
| [`AwardOrganization`](#awardorganization) | Organizacja / festiwal przyznający nagrodę. |
| [`PersonAward`](#personaward) | Nagroda lub nominacja osoby (`/person/{id}/awards`). |
| [`PersonCounters`](#personcounters) | Liczniki zasobów osoby (`/person/{id}/counters`). |
| [`PersonRole`](#personrole) | Pozycja filmografii osoby (`/person/{id}/roles/{profession}`). |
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

## `PersonBiography`

Biografia osoby (`/person/{id}/biographies`).

| Pole | Typ | Alias JSON | Domyślnie |
|---|---|---|---|
| `id` | `int \| None` | auto (camelCase) | `None` |
| `person` | `int \| None` | auto (camelCase) | `None` |
| `user` | `int \| None` | auto (camelCase) | `None` |
| `description` | `str \| None` | auto (camelCase) | `None` |

**Właściwości i metody pochodne:**

- `plain_description` — `str | None` (`@property`) — biografia bez znaczników.
- `description_entities` — `list[MarkupEntity]` (`@property`) — lista referencji.
- `parse_description()` — `ParsedText` — zwraca `text` i `entities`.

## `AwardCategory`

Kategoria nagrody.

| Pole | Typ | Alias JSON | Domyślnie |
|---|---|---|---|
| `id` | `int \| None` | auto (camelCase) | `None` |
| `name` | `str \| None` | auto (camelCase) | `None` |
| `priority` | `int \| None` | auto (camelCase) | `None` |
| `person_related` | `bool \| None` | `personRelated` | `None` |
| `video_related` | `bool \| None` | `videoRelated` | `None` |

## `AwardRef`

Statuetka / nazwa nagrody.

| Pole | Typ | Alias JSON | Domyślnie |
|---|---|---|---|
| `id` | `int \| None` | auto (camelCase) | `None` |
| `name` | `str \| None` | auto (camelCase) | `None` |
| `priority` | `int \| None` | auto (camelCase) | `None` |
| `path` | `str \| None` | auto (camelCase) | `None` |

## `AwardOrganization`

Organizacja / festiwal przyznający nagrodę.

| Pole | Typ | Alias JSON | Domyślnie |
|---|---|---|---|
| `id` | `int \| None` | auto (camelCase) | `None` |
| `name` | `str \| None` | auto (camelCase) | `None` |
| `priority` | `int \| None` | auto (camelCase) | `None` |
| `festival_with_votes` | `bool \| None` | `festivalWithVotes` | `None` |
| `block_questionnaire_results` | `bool \| None` | `blockQuestionnaireResults` | `None` |

## `PersonAward`

Nagroda lub nominacja osoby (`/person/{id}/awards`).

| Pole | Typ | Alias JSON | Domyślnie |
|---|---|---|---|
| `won` | `bool \| None` | auto (camelCase) | `None` |
| `film` | `int \| None` | auto (camelCase) | `None` |
| `category` | `AwardCategory \| None` | auto (camelCase) | `None` |
| `award` | `AwardRef \| None` | auto (camelCase) | `None` |
| `organization` | `AwardOrganization \| None` | auto (camelCase) | `None` |

## `PersonCounters`

Liczniki zasobów osoby (`/person/{id}/counters`).

| Pole | Typ | Alias JSON | Domyślnie |
|---|---|---|---|
| `descriptions` | `int` | auto (camelCase) | `0` |
| `awards` | `int` | auto (camelCase) | `0` |
| `nominations` | `int` | auto (camelCase) | `0` |
| `photos` | `int` | auto (camelCase) | `0` |
| `curiosities` | `int` | auto (camelCase) | `0` |
| `posters` | `int` | auto (camelCase) | `0` |
| `video` | `int` | auto (camelCase) | `0` |
| `role_counts` | `dict[str, int]` | `roleCounts` | `dict()` |
| `productions_count` | `int` | `productionsCount` | `0` |

## `PersonRole`

Pozycja filmografii osoby (`/person/{id}/roles/{profession}`).

| Pole | Typ | Alias JSON | Domyślnie |
|---|---|---|---|
| `id` | `int` | auto (camelCase) | *wymagane* |
| `film` | `int` | auto (camelCase) | *wymagane* |
| `film_entity_name` | `str \| None` | `filmEntityName` | `None` |
| `title_year` | `int \| None` | `titleYear` | `None` |
| `profession` | `str \| None` | auto (camelCase) | `None` |

## `PersonRoleRating`

Ocena filmu w filmografii twórcy (`/person/{id}/roles/{profession}/ratings`).

| Pole | Typ | Alias JSON | Domyślnie |
|---|---|---|---|
| `id` | `int` | auto (camelCase) | *wymagane* |
| `film` | `int` | auto (camelCase) | *wymagane* |
| `count` | `int` | auto (camelCase) | `0` |
| `rate` | `float \| None` | auto (camelCase) | `None` |
| `entity_name` | `str \| None` | `entityName` | `None` |

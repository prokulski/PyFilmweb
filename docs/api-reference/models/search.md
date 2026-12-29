[API Reference](../index.md) / [models](index.md) / **search**

# Wyszukiwarka i gatunki

Modele odpowiedzi dla `client.search` oraz słownika `client.films.get_genres()`.

## Modele w tym module

| Model | Opis |
|---|---|
| [`SearchCount`](#searchcount) | Liczba wyników wyszukiwania w kategorii. |
| [`CastMemberRef`](#castmemberref) | Skrócona referencja do aktora/twórcy w wynikach wyszukiwania. |
| [`SearchHit`](#searchhit) | Pojedyncze trafienie wyszukiwarki. |
| [`SearchResponse`](#searchresponse) | Pełna odpowiedź `/search`. |
| [`SearchCategoryResponse`](#searchcategoryresponse) | Odpowiedź `/live/search`, `/films/search`, `/serials/search`, `/persons/search`. |
| [`GenreName`](#genrename) | Nazwa gatunku filmowego. |
| [`Genre`](#genre) | Pozycja słownika gatunków (`/genres`). |

## `SearchCount`

Liczba wyników wyszukiwania w kategorii.

| Pole | Typ | Alias JSON | Domyślnie |
|---|---|---|---|
| `type` | `str` | auto (camelCase) | *wymagane* |
| `count` | `int` | auto (camelCase) | *wymagane* |

## `CastMemberRef`

Skrócona referencja do aktora/twórcy w wynikach wyszukiwania.

| Pole | Typ | Alias JSON | Domyślnie |
|---|---|---|---|
| `id` | `int` | auto (camelCase) | *wymagane* |
| `name` | `str` | auto (camelCase) | *wymagane* |

## `SearchHit`

Pojedyncze trafienie wyszukiwarki.

| Pole | Typ | Alias JSON | Domyślnie |
|---|---|---|---|
| `id` | `int` | auto (camelCase) | *wymagane* |
| `type` | `str` | auto (camelCase) | *wymagane* |
| `matched_title` | `str \| None` | `matchedTitle` | `None` |
| `matched_name` | `str \| None` | `matchedName` | `None` |
| `matched_lang` | `str \| None` | `matchedLang` | `None` |
| `film_main_cast` | `list[CastMemberRef]` | `filmMainCast` | `list()` |

**Właściwości i metody pochodne:**

- `display_title` — `str | None` (`@property`) — `matched_title or matched_name`.

## `SearchResponse`

Pełna odpowiedź `/search`.

| Pole | Typ | Alias JSON | Domyślnie |
|---|---|---|---|
| `search_counts` | `list[SearchCount]` | `searchCounts` | `list()` |
| `search_hits` | `list[SearchHit]` | `searchHits` | `list()` |

## `SearchCategoryResponse`

Odpowiedź `/live/search`, `/films/search`, `/serials/search`, `/persons/search`.

| Pole | Typ | Alias JSON | Domyślnie |
|---|---|---|---|
| `total` | `int` | auto (camelCase) | `0` |
| `search_hits` | `list[SearchHit]` | `searchHits` | `list()` |

## `GenreName`

Nazwa gatunku filmowego.

| Pole | Typ | Alias JSON | Domyślnie |
|---|---|---|---|
| `text` | `str` | auto (camelCase) | *wymagane* |

## `Genre`

Pozycja słownika gatunków (`/genres`).

| Pole | Typ | Alias JSON | Domyślnie |
|---|---|---|---|
| `id` | `int` | auto (camelCase) | *wymagane* |
| `name` | `GenreName \| None` | auto (camelCase) | `None` |
| `name_key` | `str \| None` | `nameKey` | `None` |

[API Reference](../index.md) / [search](index.md) / **films**

# `search.films`

Wyszukiwanie wyłącznie filmów.

```python
# sync
client.search.films(query: str, page: int = 1) -> SearchCategoryResponse

# async
await client.search.films(query: str, page: int = 1) -> SearchCategoryResponse
```

**Endpoint:** `GET /films/search?query=...&page=...`

Zwraca `SearchCategoryResponse` ograniczony do filmów.

## Parametry

| Parametr | Typ | Domyślnie | Opis |
|---|---|---|---|
| `query` | `str` | *wymagany* | Szukana fraza. |
| `page` | `int` | `1` | Numer strony (domyślnie `1`). |

## Zwracana wartość

Typ: `SearchCategoryResponse` — pełna dokumentacja modeli: [`SearchCategoryResponse`](../models/search.md#searchcategoryresponse), [`SearchHit`](../models/search.md#searchhit), [`CastMemberRef`](../models/search.md#castmemberref).

### Pola `SearchCategoryResponse`

| Pole | Typ | Alias JSON | Domyślnie |
|---|---|---|---|
| `total` | `int` | auto (camelCase) | `0` |
| `search_hits` | `list[SearchHit]` | `searchHits` | `list()` |

## Przykład

```python
with FilmwebClient() as client:
    res = client.search.films("shrek", page=1)
    print([(h.id, h.display_title) for h in res.search_hits[:5]])
```

## Zobacz też

- [`search.all`](all.md)
- [`films.get_info`](../films/get_info.md)

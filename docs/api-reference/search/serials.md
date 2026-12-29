[API Reference](../index.md) / [search](index.md) / **serials**

# `search.serials`

Wyszukiwanie wyłącznie seriali.

```python
# sync
client.search.serials(query: str, page: int = 1) -> SearchCategoryResponse

# async
await client.search.serials(query: str, page: int = 1) -> SearchCategoryResponse
```

**Endpoint:** `GET /serials/search?query=...&page=...`

Zwraca `SearchCategoryResponse` ograniczony do seriali.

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
    res = client.search.serials("breaking bad", page=1)
    print([(h.id, h.display_title) for h in res.search_hits])
```

## Zobacz też

- [`search.all`](all.md)
- [`films.get_serial_seasons`](../films/get_serial_seasons.md)

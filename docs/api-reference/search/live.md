[API Reference](../index.md) / [search](index.md) / **live**

# `search.live`

Szybkie wyszukiwanie / autocomplete z główną obsadą.

```python
# sync
client.search.live(query: str) -> SearchCategoryResponse

# async
await client.search.live(query: str) -> SearchCategoryResponse
```

**Endpoint:** `GET /live/search?query=...`

Zwraca `SearchCategoryResponse` z polem `total` i listą `search_hits`.

## Parametry

| Parametr | Typ | Domyślnie | Opis |
|---|---|---|---|
| `query` | `str` | *wymagany* | Szukana fraza. |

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
    res = client.search.live("diuna")
    print("Trafień:", res.total)
    for hit in res.search_hits[:3]:
        print(hit.type, hit.id, hit.display_title)
```

## Zobacz też

- [`search.all`](all.md)

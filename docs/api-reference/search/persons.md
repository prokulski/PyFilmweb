[API Reference](../index.md) / [search](index.md) / **persons**

# `search.persons`

Wyszukiwanie wyłącznie osób (aktorzy, reżyserzy, ekipa).

```python
# sync
client.search.persons(query: str, page: int = 1) -> SearchCategoryResponse

# async
await client.search.persons(query: str, page: int = 1) -> SearchCategoryResponse
```

**Endpoint:** `GET /persons/search?query=...&page=...`

Zwraca `SearchCategoryResponse` ograniczony do osób (API zwykle zwraca samo `id` i `type`; nazwę pobierzesz przez `persons.get_info(hit.id)`).

## Parametry

| Parametr | Typ | Domyślnie | Opis |
|---|---|---|---|
| `query` | `str` | *wymagany* | Szukana fraza. |
| `page` | `int` | `1` | Numer strony (domyślnie `1`). |

## Zwracana wartość

Typ: `SearchCategoryResponse` — pełna dokumentacja modeli: [`SearchCategoryResponse`](../models/search.md#searchcategoryresponse), [`SearchHit`](../models/search.md#searchhit).

### Pola `SearchCategoryResponse`

| Pole | Typ | Alias JSON | Domyślnie |
|---|---|---|---|
| `total` | `int` | auto (camelCase) | `0` |
| `search_hits` | `list[SearchHit]` | `searchHits` | `list()` |

## Przykład

```python
with FilmwebClient() as client:
    res = client.search.persons("spielberg", page=1)
    for hit in res.search_hits[:3]:
        print(hit.id, client.persons.get_info(hit.id).name)
```

## Zobacz też

- [`search.all`](all.md)
- [`persons.get_info`](../persons/get_info.md)

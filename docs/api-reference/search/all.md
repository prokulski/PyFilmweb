[API Reference](../index.md) / [search](index.md) / **all**

# `search.all`

Globalne wyszukiwanie we wszystkich kategoriach z licznikami.

```python
# sync
client.search.all(query: str, page: int = 1) -> SearchResponse

# async
await client.search.all(query: str, page: int = 1) -> SearchResponse
```

**Endpoint:** `GET /search?query=...&page=...`

Zwraca `SearchResponse` z `search_counts` (liczba wyników per kategoria) i `search_hits` (`display_title` ujednolica `matched_title` i `matched_name`).

## Parametry

| Parametr | Typ | Domyślnie | Opis |
|---|---|---|---|
| `query` | `str` | *wymagany* | Szukana fraza. |
| `page` | `int` | `1` | Numer strony (domyślnie `1`). |

## Zwracana wartość

Typ: `SearchResponse` — pełna dokumentacja modeli: [`SearchResponse`](../models/search.md#searchresponse), [`SearchCount`](../models/search.md#searchcount), [`SearchHit`](../models/search.md#searchhit), [`CastMemberRef`](../models/search.md#castmemberref).

### Pola `SearchResponse`

| Pole | Typ | Alias JSON | Domyślnie |
|---|---|---|---|
| `search_counts` | `list[SearchCount]` | `searchCounts` | `list()` |
| `search_hits` | `list[SearchHit]` | `searchHits` | `list()` |

## Przykład

```python
with FilmwebClient() as client:
    res = client.search.all("shrek", page=1)
    print([(c.type, c.count) for c in res.search_counts])
    for hit in res.search_hits[:3]:
        print(f"[{hit.type}] {hit.display_title} (ID: {hit.id})")
```

## Zobacz też

- [`search.films`](films.md)
- [`search.serials`](serials.md)
- [`search.persons`](persons.md)

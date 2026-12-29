[API Reference](../index.md) / [search](index.md) / **films**

# `search.films`

Wyszukiwanie wyłącznie filmów.

```python
# sync
client.search.films(query: str, page: int = 1) -> dict[str, Any]

# async
await client.search.films(query: str, page: int = 1) -> dict[str, Any]
```

**Endpoint:** `GET /films/search?query=...&page=...`

Zwraca surową stronę wyników ograniczoną do kategorii filmów.

## Parametry

| Parametr | Typ | Domyślnie | Opis |
|---|---|---|---|
| `query` | `str` | *wymagany* | Szukana fraza. |
| `page` | `int` | `1` | Numer strony (domyślnie `1`). |

## Zwracana wartość

Typ: `dict[str, Any]`

## Przykład

```python
with FilmwebClient() as client:
    films = client.search.films("shrek", page=1)
```

## Zobacz też

- [`search.all`](all.md)
- [`films.get_info`](../films/get_info.md)

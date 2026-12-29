[API Reference](../index.md) / [search](index.md) / **serials**

# `search.serials`

Wyszukiwanie wyłącznie seriali.

```python
# sync
client.search.serials(query: str, page: int = 1) -> dict[str, Any]

# async
await client.search.serials(query: str, page: int = 1) -> dict[str, Any]
```

**Endpoint:** `GET /serials/search?query=...&page=...`

Zwraca surową stronę wyników ograniczoną do kategorii seriali.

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
    serials = client.search.serials("breaking bad", page=1)
```

## Zobacz też

- [`search.all`](all.md)
- [`films.get_serial_seasons`](../films/get_serial_seasons.md)

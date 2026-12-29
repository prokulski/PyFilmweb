[API Reference](../index.md) / [search](index.md) / **persons**

# `search.persons`

Wyszukiwanie wyłącznie osób (aktorzy, reżyserzy, ekipa).

```python
# sync
client.search.persons(query: str, page: int = 1) -> dict[str, Any]

# async
await client.search.persons(query: str, page: int = 1) -> dict[str, Any]
```

**Endpoint:** `GET /persons/search?query=...&page=...`

Zwraca surową stronę wyników ograniczoną do kategorii osób.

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
    people = client.search.persons("spielberg", page=1)
```

## Zobacz też

- [`search.all`](all.md)
- [`persons.get_info`](../persons/get_info.md)

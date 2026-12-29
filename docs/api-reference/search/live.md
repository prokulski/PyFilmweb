[API Reference](../index.md) / [search](index.md) / **live**

# `search.live`

Szybkie wyszukiwanie / autocomplete z główną obsadą.

```python
# sync
client.search.live(query: str) -> dict[str, Any]

# async
await client.search.live(query: str) -> dict[str, Any]
```

**Endpoint:** `GET /live/search?query=...`

Zwraca surowy słownik z podpowiedziami na żywo.

## Parametry

| Parametr | Typ | Domyślnie | Opis |
|---|---|---|---|
| `query` | `str` | *wymagany* | Szukana fraza. |

## Zwracana wartość

Typ: `dict[str, Any]`

## Przykład

```python
with FilmwebClient() as client:
    suggestions = client.search.live("diuna")
```

## Zobacz też

- [`search.all`](all.md)

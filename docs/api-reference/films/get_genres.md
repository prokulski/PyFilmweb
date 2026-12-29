[API Reference](../index.md) / [films](index.md) / **get_genres**

# `films.get_genres`

Słownik wszystkich gatunków filmowych.

```python
# sync
client.films.get_genres() -> list[Genre]

# async
await client.films.get_genres() -> list[Genre]
```

**Endpoint:** `GET /genres`

Zwraca listę `Genre` z ID, kluczem i polską nazwą w `name.text`.

## Zwracana wartość

Typ: `list[Genre]` — pełna dokumentacja modeli: [`Genre`](../models/search.md#genre), [`GenreName`](../models/search.md#genrename).

### Pola `Genre`

| Pole | Typ | Alias JSON | Domyślnie |
|---|---|---|---|
| `id` | `int` | auto (camelCase) | *wymagane* |
| `name` | `GenreName \| None` | auto (camelCase) | `None` |
| `name_key` | `str \| None` | `nameKey` | `None` |

## Przykład

```python
with FilmwebClient() as client:
    for g in client.films.get_genres()[:10]:
        print(g.id, g.name.text if g.name else "-")
```

## Zobacz też

- [`films.get_preview`](get_preview.md)

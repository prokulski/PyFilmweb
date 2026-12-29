[API Reference](../index.md) / [films](index.md) / **get_festivals**

# `films.get_festivals`

Lista festiwali filmowych i organizacji przyznających nagrody.

```python
# sync
client.films.get_festivals() -> list[Festival]

# async
await client.films.get_festivals() -> list[Festival]
```

**Endpoint:** `GET /awards/festivals`

Zwraca listę `Festival` (`id`, `name`, `full_name`, `path`).

## Zwracana wartość

Typ: `list[Festival]` — pełna dokumentacja modeli: [`Festival`](../models/film.md#festival).

### Pola `Festival`

| Pole | Typ | Alias JSON | Domyślnie |
|---|---|---|---|
| `id` | `int` | auto (camelCase) | *wymagane* |
| `name` | `str \| None` | auto (camelCase) | `None` |
| `full_name` | `str \| None` | `fullName` | `None` |
| `path` | `str \| None` | auto (camelCase) | `None` |

## Przykład

```python
with FilmwebClient() as client:
    for f in client.films.get_festivals()[:5]:
        print(f.id, f.name, "-", f.full_name)
```

## Zobacz też

- [`persons.get_awards`](../persons/get_awards.md)

[API Reference](../index.md) / [films](index.md) / **get_counters**

# `films.get_counters`

Liczniki nagród, nominacji, zdjęć, plakatów, zwiastunów i ról.

```python
# sync
client.films.get_counters(film_id: int) -> FilmCounters

# async
await client.films.get_counters(film_id: int) -> FilmCounters
```

**Endpoint:** `GET /film/{film_id}/counters`

Przydatne m.in. do sprawdzenia, czy film ma obsadę pod kluczem `actors` czy `voices` (`counters.role_counts`).

## Parametry

| Parametr | Typ | Domyślnie | Opis |
|---|---|---|---|
| `film_id` | `int` | *wymagany* | ID filmu w Filmweb. |

## Zwracana wartość

Typ: `FilmCounters` — pełna dokumentacja modeli: [`FilmCounters`](../models/film.md#filmcounters).

### Pola `FilmCounters`

| Pole | Typ | Alias JSON | Domyślnie |
|---|---|---|---|
| `awards` | `int` | auto (camelCase) | `0` |
| `nominations` | `int` | auto (camelCase) | `0` |
| `photos` | `int` | auto (camelCase) | `0` |
| `relateds` | `int` | auto (camelCase) | `0` |
| `episodes` | `int` | auto (camelCase) | `0` |
| `posters` | `int` | auto (camelCase) | `0` |
| `videos` | `int` | auto (camelCase) | `0` |
| `role_counts` | `dict[str, int]` | `roleCounts` | `dict()` |
| `new` | `bool` | auto (camelCase) | `False` |

## Przykład

```python
with FilmwebClient() as client:
    counters = client.films.get_counters(9509)
    print(f"Nagrody: {counters.awards}, nominacje: {counters.nominations}")
    print("Role:", counters.role_counts)
```

## Zobacz też

- [`films.get_roles`](get_roles.md)
- [`films.get_photos`](get_photos.md)

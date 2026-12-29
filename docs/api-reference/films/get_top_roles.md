[API Reference](../index.md) / [films](index.md) / **get_top_roles**

# `films.get_top_roles`

Główne, najlepiej oceniane role aktorskie w filmie.

```python
# sync
client.films.get_top_roles(film_id: int) -> list[TopRole]

# async
await client.films.get_top_roles(film_id: int) -> list[TopRole]
```

**Endpoint:** `GET /film/{film_id}/top-roles`

Zwraca listę `TopRole` z oceną roli (`rate`), liczbą głosów (`count`) oraz ID osoby (`person`).

## Parametry

| Parametr | Typ | Domyślnie | Opis |
|---|---|---|---|
| `film_id` | `int` | *wymagany* | ID filmu w Filmweb. |

## Zwracana wartość

Typ: `list[TopRole]` — pełna dokumentacja modeli: [`TopRole`](../models/film.md#toprole).

### Pola `TopRole`

| Pole | Typ | Alias JSON | Domyślnie |
|---|---|---|---|
| `id` | `int` | auto (camelCase) | *wymagane* |
| `person` | `int` | auto (camelCase) | *wymagane* |
| `count` | `int` | auto (camelCase) | `0` |
| `rate` | `float \| None` | auto (camelCase) | `None` |
| `profession` | `str \| None` | auto (camelCase) | `None` |

## Przykład

```python
with FilmwebClient() as client:
    for r in client.films.get_top_roles(1211)[:3]:
        print(f"Person {r.person}: {r.rate:.2f}/10 ({r.count} głosów)")
```

## Zobacz też

- [`films.get_roles`](get_roles.md)
- [`films.get_actor_characters`](get_actor_characters.md)

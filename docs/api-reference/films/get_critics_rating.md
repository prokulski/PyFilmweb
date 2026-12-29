[API Reference](../index.md) / [films](index.md) / **get_critics_rating**

# `films.get_critics_rating`

Liczba ocen krytyków i ich średnia ocena.

```python
# sync
client.films.get_critics_rating(film_id: int) -> CriticsRating

# async
await client.films.get_critics_rating(film_id: int) -> CriticsRating
```

**Endpoint:** `GET /film/{film_id}/critics/rating`

Gdy film nie ma jeszcze ocen krytyków (`null` lub puste body), **zawsze** zwraca `CriticsRating(count=0, rate=None)`. `/api/v1` Filmwebu nie udostępnia pojedynczych ocen poszczególnych krytyków ani rozkładu 1–10 dla krytyków.

## Parametry

| Parametr | Typ | Domyślnie | Opis |
|---|---|---|---|
| `film_id` | `int` | *wymagany* | ID filmu w Filmweb. |

## Zwracana wartość

Typ: `CriticsRating` — pełna dokumentacja modeli: [`CriticsRating`](../models/film.md#criticsrating).

### Pola `CriticsRating`

| Pole | Typ | Alias JSON | Domyślnie |
|---|---|---|---|
| `count` | `int` | auto (camelCase) | `0` |
| `rate` | `float \| None` | auto (camelCase) | `None` |

## Przykład

```python
with FilmwebClient() as client:
    critics = client.films.get_critics_rating(1211)
    print(f"Krytycy: {critics.rate:.2f}/10 ({critics.count} ocen)")

    empty = client.films.get_critics_rating(10117433)
    print(empty)  # CriticsRating(count=0, rate=None)
```

## Zobacz też

- [`films.get_critics_ids`](get_critics_ids.md)
- [`films.get_rating`](get_rating.md)

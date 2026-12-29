[API Reference](../index.md) / [films](index.md) / **get_rating**

# `films.get_rating`

Ocena społeczności, liczba głosów, „chcę zobaczyć” i rozkład 1–10.

```python
# sync
client.films.get_rating(film_id: int) -> FilmRating

# async
await client.films.get_rating(film_id: int) -> FilmRating
```

**Endpoint:** `GET /film/{film_id}/rating`

Przy pustej odpowiedzi zwraca `FilmRating(id=film_id)` z zerowymi licznikami. Właściwość `vote_distribution` daje słownik `{1: ..., ..., 10: ...}`.

## Parametry

| Parametr | Typ | Domyślnie | Opis |
|---|---|---|---|
| `film_id` | `int` | *wymagany* | ID filmu w Filmweb. |

## Zwracana wartość

Typ: `FilmRating` — pełna dokumentacja modeli: [`FilmRating`](../models/film.md#filmrating).

### Pola `FilmRating`

| Pole | Typ | Alias JSON | Domyślnie |
|---|---|---|---|
| `id` | `int \| None` | auto (camelCase) | `None` |
| `count` | `int` | auto (camelCase) | `0` |
| `rate` | `float \| None` | auto (camelCase) | `None` |
| `count_want_to_see` | `int` | `countWantToSee` | `0` |
| `count_vote1` | `int` | `countVote1` | `0` |
| `count_vote2` | `int` | `countVote2` | `0` |
| `count_vote3` | `int` | `countVote3` | `0` |
| `count_vote4` | `int` | `countVote4` | `0` |
| `count_vote5` | `int` | `countVote5` | `0` |
| `count_vote6` | `int` | `countVote6` | `0` |
| `count_vote7` | `int` | `countVote7` | `0` |
| `count_vote8` | `int` | `countVote8` | `0` |
| `count_vote9` | `int` | `countVote9` | `0` |
| `count_vote10` | `int` | `countVote10` | `0` |

**Właściwości i metody pochodne:**

- `vote_distribution` — `dict[int, int]` (`@property`) — mapa `{1: count_vote1, ..., 10: count_vote10}`.

## Przykład

```python
with FilmwebClient() as client:
    rating = client.films.get_rating(1211)
    print(f"Społeczność: {rating.rate:.2f}/10 ({rating.count} głosów)")
    print("Rozkład 1–10:", rating.vote_distribution)
```

## Zobacz też

- [`films.get_critics_rating`](get_critics_rating.md)
- [`films.get_serial_season_rating`](get_serial_season_rating.md)

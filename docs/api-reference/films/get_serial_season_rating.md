[API Reference](../index.md) / [films](index.md) / **get_serial_season_rating**

# `films.get_serial_season_rating`

Ocena społeczności i rozkład głosów dla konkretnego sezonu serialu.

```python
# sync
client.films.get_serial_season_rating(serial_id: int, season_number: int = 1) -> FilmRating

# async
await client.films.get_serial_season_rating(serial_id: int, season_number: int = 1) -> FilmRating
```

**Endpoint:** `GET /serial/{serial_id}/season/{season_number}/rating`

Zwraca ten sam model `FilmRating` co `get_rating` (w tym `vote_distribution`).

## Parametry

| Parametr | Typ | Domyślnie | Opis |
|---|---|---|---|
| `serial_id` | `int` | *wymagany* | ID serialu w Filmweb. |
| `season_number` | `int` | `1` | Numer sezonu (1-indeksowany, domyślnie `1`). |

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
    s1 = client.films.get_serial_season_rating(serial_id, season_number=1)
    print(s1.rate, s1.count)
```

## Zobacz też

- [`films.get_serial_seasons`](get_serial_seasons.md)
- [`films.get_rating`](get_rating.md)

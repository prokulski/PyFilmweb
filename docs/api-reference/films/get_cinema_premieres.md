[API Reference](../index.md) / [films](index.md) / **get_cinema_premieres**

# `films.get_cinema_premieres`

Kalendarz premier kinowych posortowany chronologicznie.

```python
# sync
client.films.get_cinema_premieres() -> list[CinemaPremiereDay]

# async
await client.films.get_cinema_premieres() -> list[CinemaPremiereDay]
```

**Endpoint:** `GET /film/premieres/cinema`

Zwraca listę `CinemaPremiereDay` (`premiere_date: date`, `film_ids: list[int]`) posortowaną rosnąco po dacie premiery.

## Zwracana wartość

Typ: `list[CinemaPremiereDay]` — pełna dokumentacja modeli: [`CinemaPremiereDay`](../models/film.md#cinemapremiereday).

### Pola `CinemaPremiereDay`

| Pole | Typ | Alias JSON | Domyślnie |
|---|---|---|---|
| `premiere_date` | `date` | `premiereDate` | *wymagane* |
| `film_ids` | `list[int]` | `filmIds` | `list()` |

## Przykład

```python
with FilmwebClient() as client:
    for day in client.films.get_cinema_premieres()[:3]:
        print(day.premiere_date, day.film_ids)
```

## Zobacz też

- [`films.get_popular_in_cinema`](get_popular_in_cinema.md)
- [`films.get_dates`](get_dates.md)

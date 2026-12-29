[API Reference](../index.md) / [cinema](index.md) / **get_film_seances**

# `cinema.get_film_seances`

Dokładne godziny seansów filmu w kinie i linki do zakupu biletów.

```python
# sync
client.cinema.get_film_seances(film_id: int, cinema_id: int, on_date: date | str | None = None) -> list[Seance]

# async
await client.cinema.get_film_seances(film_id: int, cinema_id: int, on_date: date | str | None = None) -> list[Seance]
```

**Endpoint:** `GET /film/{film_id}/cinemas/{cinema_id}/seances?date=YYYY-MM-DD`

Pole `order_links` zawiera mapę godzina → link do zakupu biletu.

## Parametry

| Parametr | Typ | Domyślnie | Opis |
|---|---|---|---|
| `film_id` | `int` | *wymagany* | ID filmu. |
| `cinema_id` | `int` | *wymagany* | ID kina. |
| `on_date` | `date \| str \| None` | `None` | Data (`date | str | None`, domyślnie dziś). |

## Zwracana wartość

Typ: `list[Seance]` — pełna dokumentacja modeli: [`Seance`](../models/cinema.md#seance).

### Pola `Seance`

| Pole | Typ | Alias JSON | Domyślnie |
|---|---|---|---|
| `film` | `int \| None` | auto (camelCase) | `None` |
| `date` | `str \| None` | auto (camelCase) | `None` |
| `hours` | `str \| None` | auto (camelCase) | `None` |
| `subtitles` | `str \| None` | auto (camelCase) | `None` |
| `dubbing` | `str \| None` | auto (camelCase) | `None` |
| `order_links` | `dict[str, str]` | `orderLinks` | `dict()` |

## Przykład

```python
from datetime import date
from pyfilmweb import FilmwebClient

with FilmwebClient() as client:
    for s in client.cinema.get_film_seances(film_id, cinema_id=556, on_date=date.today()):
        print(s.hours, s.order_links)
```

## Zobacz też

- [`cinema.get_film_cinemas_in_city`](get_film_cinemas_in_city.md)
- [`cinema.get_seances`](get_seances.md)

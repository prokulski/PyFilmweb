[API Reference](../index.md) / [cinema](index.md) / **get_seances**

# `cinema.get_seances`

Pełny repertuar kina na wybrany dzień.

```python
# sync
client.cinema.get_seances(cinema_id: int, on_date: date | str | None = None) -> list[Seance]

# async
await client.cinema.get_seances(cinema_id: int, on_date: date | str | None = None) -> list[Seance]
```

**Endpoint:** `GET /cinema/{cinema_id}/seances?date=YYYY-MM-DD`

Zwraca listę `Seance` (ID filmu, godziny, napisy, dubbing). Przy `on_date=None` pobiera dzisiejszy repertuar.

## Parametry

| Parametr | Typ | Domyślnie | Opis |
|---|---|---|---|
| `cinema_id` | `int` | *wymagany* | ID kina w Filmweb. |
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
    for s in client.cinema.get_seances(55, on_date=date.today())[:5]:
        if s.film is not None:
            print(client.films.get_info(s.film).title, "->", s.hours, s.subtitles)
```

## Zobacz też

- [`cinema.get_film_seances`](get_film_seances.md)
- [`films.get_info`](../films/get_info.md)

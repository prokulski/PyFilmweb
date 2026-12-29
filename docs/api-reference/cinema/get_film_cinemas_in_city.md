[API Reference](../index.md) / [cinema](index.md) / **get_film_cinemas_in_city**

# `cinema.get_film_cinemas_in_city`

Kina w mieście grające dany film wraz z dostępnymi datami.

```python
# sync
client.cinema.get_film_cinemas_in_city(film_id: int, city_id: int) -> FilmCinemasInCity

# async
await client.cinema.get_film_cinemas_in_city(film_id: int, city_id: int) -> FilmCinemasInCity
```

**Endpoint:** `GET /film/{film_id}/cinemas/city/{city_id}`

Zwraca `FilmCinemasInCity` z listą obiektów `FilmCinema` (`id`, `name`, `dates`, `latitude`, `longitude`, `multiplex`).

## Parametry

| Parametr | Typ | Domyślnie | Opis |
|---|---|---|---|
| `film_id` | `int` | *wymagany* | ID filmu w Filmweb. |
| `city_id` | `int` | *wymagany* | ID miasta (np. `28` — Warszawa). |

## Zwracana wartość

Typ: `FilmCinemasInCity` — pełna dokumentacja modeli: [`FilmCinemasInCity`](../models/cinema.md#filmcinemasincity), [`FilmCinema`](../models/cinema.md#filmcinema).

### Pola `FilmCinemasInCity`

| Pole | Typ | Alias JSON | Domyślnie |
|---|---|---|---|
| `cinemas` | `list[FilmCinema]` | auto (camelCase) | `list()` |

## Przykład

```python
with FilmwebClient() as client:
    data = client.cinema.get_film_cinemas_in_city(film_id, city_id=28)
    for c in data.cinemas[:5]:
        print(f"{c.name}: {', '.join(c.dates)}")
```

## Zobacz też

- [`cinema.get_film_seances`](get_film_seances.md)
- [`films.get_popular_in_cinema`](../films/get_popular_in_cinema.md)

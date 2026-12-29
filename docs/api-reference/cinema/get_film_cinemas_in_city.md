[API Reference](../index.md) / [cinema](index.md) / **get_film_cinemas_in_city**

# `cinema.get_film_cinemas_in_city`

Kina w mieście grające dany film wraz z dostępnymi datami.

```python
# sync
client.cinema.get_film_cinemas_in_city(film_id: int, city_id: int) -> dict[str, Any]

# async
await client.cinema.get_film_cinemas_in_city(film_id: int, city_id: int) -> dict[str, Any]
```

**Endpoint:** `GET /film/{film_id}/cinemas/city/{city_id}`

Zwraca surowy słownik z listą kin pod kluczem `cinemas`.

## Parametry

| Parametr | Typ | Domyślnie | Opis |
|---|---|---|---|
| `film_id` | `int` | *wymagany* | ID filmu w Filmweb. |
| `city_id` | `int` | *wymagany* | ID miasta (np. `28` — Warszawa). |

## Zwracana wartość

Typ: `dict[str, Any]`

## Przykład

```python
with FilmwebClient() as client:
    data = client.cinema.get_film_cinemas_in_city(film_id, city_id=28)
    print("Liczba kin grających film:", len(data.get("cinemas", [])))
```

## Zobacz też

- [`cinema.get_film_seances`](get_film_seances.md)
- [`films.get_popular_in_cinema`](../films/get_popular_in_cinema.md)

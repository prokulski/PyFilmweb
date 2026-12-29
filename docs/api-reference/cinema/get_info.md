[API Reference](../index.md) / [cinema](index.md) / **get_info**

# `cinema.get_info`

Szczegóły kina: adres i współrzędne geograficzne.

```python
# sync
client.cinema.get_info(cinema_id: int) -> CinemaInfo

# async
await client.cinema.get_info(cinema_id: int) -> CinemaInfo
```

**Endpoint:** `GET /cinema/{cinema_id}/info`

Model `CinemaInfo` ujednolica niespójne nazwy pól współrzędnych (`lat`/`latitude`, `lon`/`longitude`).

## Parametry

| Parametr | Typ | Domyślnie | Opis |
|---|---|---|---|
| `cinema_id` | `int` | *wymagany* | ID kina w Filmweb (np. `55` — Kinoteka). |

## Zwracana wartość

Typ: `CinemaInfo` — pełna dokumentacja modeli: [`CinemaInfo`](../models/cinema.md#cinemainfo).

### Pola `CinemaInfo`

| Pole | Typ | Alias JSON | Domyślnie |
|---|---|---|---|
| `name` | `str` | auto (camelCase) | *wymagane* |
| `city` | `str \| None` | auto (camelCase) | `None` |
| `street` | `str \| None` | auto (camelCase) | `None` |
| `city_id` | `int \| None` | `cityId` | `None` |
| `lat` | `float \| None` | `lat` / `latitude` | `None` |
| `lon` | `float \| None` | `lon` / `longitude` | `None` |

## Przykład

```python
with FilmwebClient() as client:
    info = client.cinema.get_info(55)
    print(f"{info.name}, {info.street}, {info.city} ({info.lat}, {info.lon})")
```

## Zobacz też

- [`cinema.get_seances`](get_seances.md)
- [`cinema.get_in_city`](get_in_city.md)

[API Reference](../index.md) / [cinema](index.md) / **get_nearby_geoip**

# `cinema.get_nearby_geoip`

Najbliższe kina wykryte na podstawie adresu IP klienta.

```python
# sync
client.cinema.get_nearby_geoip() -> list[NearbyCinema]

# async
await client.cinema.get_nearby_geoip() -> list[NearbyCinema]
```

**Endpoint:** `GET /geoip/cinema`

Zwraca listę `NearbyCinema` z `id`, `city` (ID miasta do dalszych zapytań) oraz `distance`.

## Zwracana wartość

Typ: `list[NearbyCinema]` — pełna dokumentacja modeli: [`NearbyCinema`](../models/cinema.md#nearbycinema).

### Pola `NearbyCinema`

| Pole | Typ | Alias JSON | Domyślnie |
|---|---|---|---|
| `id` | `int` | auto (camelCase) | *wymagane* |
| `city` | `int` | auto (camelCase) | *wymagane* |
| `distance` | `float \| None` | auto (camelCase) | `None` |
| `iso_code` | `str \| None` | `isoCode` | `None` |

## Przykład

```python
with FilmwebClient() as client:
    nearby = client.cinema.get_nearby_geoip()
    city_id = nearby[0].city if nearby else 28  # 28 = Warszawa
    print("ID miasta:", city_id)
```

## Zobacz też

- [`cinema.get_in_city`](get_in_city.md)

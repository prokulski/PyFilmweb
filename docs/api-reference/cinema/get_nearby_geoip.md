[API Reference](../index.md) / [cinema](index.md) / **get_nearby_geoip**

# `cinema.get_nearby_geoip`

Najbliższe kina wg IP serwera wykonującego żądanie do Filmweb.

```python
# sync
client.cinema.get_nearby_geoip() -> list[NearbyCinema]

# async
await client.cinema.get_nearby_geoip() -> list[NearbyCinema]
```

**Endpoint:** `GET /geoip/cinema`

Zwraca listę `NearbyCinema` z `id`, `city` oraz `distance`.

> **Uwaga:** Filmweb zawsze bierze **IP serwera / maszyny wykonującej request** (ignoruje parametry `?ip=` oraz nagłówki `X-Forwarded-For`, `X-Real-IP`, `X-Client-IP`, `CF-Connecting-IP`). Jeśli chcesz wyszukać kina dla konkretnej lokalizacji, użyj [`cinema.get_nearby_lonlat`](get_nearby_lonlat.md).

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

- [`cinema.get_nearby_lonlat`](get_nearby_lonlat.md)
- [`cinema.get_in_city`](get_in_city.md)

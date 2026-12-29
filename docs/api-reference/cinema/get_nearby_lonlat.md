[API Reference](../index.md) / [cinema](index.md) / **get_nearby_lonlat**

# `cinema.get_nearby_lonlat`

Najbliższe kina dla wskazanych współrzędnych (`lon`, `lat`).

```python
# sync
client.cinema.get_nearby_lonlat(lon: float, lat: float) -> list[NearbyCinema]

# async
await client.cinema.get_nearby_lonlat(lon: float, lat: float) -> list[NearbyCinema]
```

**Endpoint:** `GET /geoip/cinema?latitude={lat}&longitude={lon}`

Zwraca listę najbliższych kin posortowaną po odległości, bez polegania na adresie IP serwera wykonującego żądanie. Kolejność parametrów odpowiada nazwie metody (`lon`, `lat`) — klient mapuje je na `longitude` i `latitude`.

## Parametry

| Parametr | Typ | Domyślnie | Opis |
|---|---|---|---|
| `lon` | `float` | *wymagany* | Długość geograficzna w zakresie `[-180, 180]` (np. `19.94` dla Krakowa). |
| `lat` | `float` | *wymagany* | Szerokość geograficzna w zakresie `[-90, 90]` (np. `50.06` dla Krakowa). |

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
    for c in client.cinema.get_nearby_lonlat(lon=19.94, lat=50.06):
        info = client.cinema.get_info(c.id)
        print(f"{info.name} ({info.city}) — {c.distance:.2f} km")
```

## Zobacz też

- [`cinema.get_nearby_geoip`](get_nearby_geoip.md)
- [`cinema.get_info`](get_info.md)
- [`cinema.get_in_city`](get_in_city.md)

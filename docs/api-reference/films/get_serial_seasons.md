[API Reference](../index.md) / [films](index.md) / **get_serial_seasons**

# `films.get_serial_seasons`

Lista sezonów serialu.

```python
# sync
client.films.get_serial_seasons(serial_id: int) -> list[dict[str, Any]]

# async
await client.films.get_serial_seasons(serial_id: int) -> list[dict[str, Any]]
```

**Endpoint:** `GET /serial/{serial_id}/seasons`

Zwraca listę surowych słowników opisujących sezony danego serialu.

## Parametry

| Parametr | Typ | Domyślnie | Opis |
|---|---|---|---|
| `serial_id` | `int` | *wymagany* | ID serialu w Filmweb. |

## Zwracana wartość

Typ: `list[dict[str, Any]]`

## Przykład

```python
with FilmwebClient() as client:
    seasons = client.films.get_serial_seasons(serial_id)
    print(len(seasons))
```

## Zobacz też

- [`films.get_serial_season_rating`](get_serial_season_rating.md)
- [`search.serials`](../search/serials.md)

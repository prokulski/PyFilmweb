[API Reference](../index.md) / [cinema](index.md) / **get_in_city**

# `cinema.get_in_city`

Lista kin w wybranym mieście.

```python
# sync
client.cinema.get_in_city(city_id: int) -> list[CinemaSummary]

# async
await client.cinema.get_in_city(city_id: int) -> list[CinemaSummary]
```

**Endpoint:** `GET /city/{city_id}/cinemas`

Przykładowe ID miast: Warszawa = `28`, Kraków = `2`.

## Parametry

| Parametr | Typ | Domyślnie | Opis |
|---|---|---|---|
| `city_id` | `int` | *wymagany* | ID miasta w Filmweb. |

## Zwracana wartość

Typ: `list[CinemaSummary]` — pełna dokumentacja modeli: [`CinemaSummary`](../models/cinema.md#cinemasummary).

### Pola `CinemaSummary`

| Pole | Typ | Alias JSON | Domyślnie |
|---|---|---|---|
| `id` | `int` | auto (camelCase) | *wymagane* |
| `name` | `str` | auto (camelCase) | *wymagane* |
| `latitude` | `float \| None` | auto (camelCase) | `None` |
| `longitude` | `float \| None` | auto (camelCase) | `None` |
| `multiplex` | `str \| None` | auto (camelCase) | `None` |

## Przykład

```python
with FilmwebClient() as client:
    for c in client.cinema.get_in_city(28)[:5]:
        print(f"[{c.multiplex or 'LOKALNE'}] {c.name} (ID: {c.id})")
```

## Zobacz też

- [`cinema.get_info`](get_info.md)
- [`cinema.get_seances`](get_seances.md)

[API Reference](../index.md) / [films](index.md) / **get_photos**

# `films.get_photos`

Kadry i zdjęcia z galerii filmu.

```python
# sync
client.films.get_photos(film_id: int) -> list[dict[str, Any]]

# async
await client.films.get_photos(film_id: int) -> list[dict[str, Any]]
```

**Endpoint:** `GET /film/{film_id}/photos`

Zwraca surową listę zdjęć; ścieżkę `sourcePath` zamienisz na pełny URL CDN przez `get_photo_url`.

## Parametry

| Parametr | Typ | Domyślnie | Opis |
|---|---|---|---|
| `film_id` | `int` | *wymagany* | ID filmu w Filmweb. |

## Zwracana wartość

Typ: `list[dict[str, Any]]`

## Przykład

```python
from pyfilmweb import FilmwebClient, get_photo_url

with FilmwebClient() as client:
    photos = client.films.get_photos(1211)
    if photos:
        print(get_photo_url(photos[0].get("sourcePath"), size=2))
```

## Zobacz też

- [`get_photo_url`](../helpers.md#get_photo_url)
- [`films.get_counters`](get_counters.md)

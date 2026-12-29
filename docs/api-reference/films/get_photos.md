[API Reference](../index.md) / [films](index.md) / **get_photos**

# `films.get_photos`

Kadry i zdjęcia z galerii filmu.

```python
# sync
client.films.get_photos(film_id: int) -> list[FilmPhoto]

# async
await client.films.get_photos(film_id: int) -> list[FilmPhoto]
```

**Endpoint:** `GET /film/{film_id}/photos`

Każdy `FilmPhoto` udostępnia gotowy URL CDN pod `photo_url` (`size=2`).

## Parametry

| Parametr | Typ | Domyślnie | Opis |
|---|---|---|---|
| `film_id` | `int` | *wymagany* | ID filmu w Filmweb. |

## Zwracana wartość

Typ: `list[FilmPhoto]` — pełna dokumentacja modeli: [`FilmPhoto`](../models/film.md#filmphoto).

### Pola `FilmPhoto`

| Pole | Typ | Alias JSON | Domyślnie |
|---|---|---|---|
| `id` | `int` | auto (camelCase) | *wymagane* |
| `source_path` | `str \| None` | `sourcePath` | `None` |
| `file_extension` | `str \| None` | `fileExtension` | `None` |
| `max_dimension_index` | `int \| None` | `maxDimensionIndex` | `None` |
| `film` | `int \| None` | auto (camelCase) | `None` |
| `episode_id` | `int \| None` | `episodeId` | `None` |

**Właściwości i metody pochodne:**

- `photo_url` — `str | None` (`@computed_field`) — pełny URL kadru (`size=2`).

## Przykład

```python
with FilmwebClient() as client:
    for photo in client.films.get_photos(1211)[:5]:
        print(photo.id, photo.photo_url)
```

## Zobacz też

- [`get_photo_url`](../helpers.md#get_photo_url)
- [`films.get_counters`](get_counters.md)

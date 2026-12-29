[API Reference](../index.md) / [films](index.md) / **get_videos**

# `films.get_videos`

Zwiastuny, teasery i materiały wideo filmu.

```python
# sync
client.films.get_videos(film_id: int) -> list[FilmVideo]

# async
await client.films.get_videos(film_id: int) -> list[FilmVideo]
```

**Endpoint:** `GET /film/{film_id}/videos`

Zwraca listę `FilmVideo`. ID materiału (`video.id`) możesz przekazać do `get_web_video_sources(video.id)`.

## Parametry

| Parametr | Typ | Domyślnie | Opis |
|---|---|---|---|
| `film_id` | `int` | *wymagany* | ID filmu w Filmweb. |

## Zwracana wartość

Typ: `list[FilmVideo]` — pełna dokumentacja modeli: [`FilmVideo`](../models/film.md#filmvideo).

### Pola `FilmVideo`

| Pole | Typ | Alias JSON | Domyślnie |
|---|---|---|---|
| `id` | `int` | auto (camelCase) | *wymagane* |
| `name` | `str \| None` | auto (camelCase) | `None` |
| `type` | `str \| None` | auto (camelCase) | `None` |
| `timestamp` | `datetime \| None` | auto (camelCase) | `None` |
| `thumbnail` | `str \| None` | auto (camelCase) | `None` |
| `comments` | `int` | auto (camelCase) | `0` |

## Przykład

```python
with FilmwebClient() as client:
    for v in client.films.get_videos(10068059):
        print(v.id, v.name, v.type, v.timestamp)
```

## Zobacz też

- [`films.get_web_video_sources`](get_web_video_sources.md)
- [`get_video_stream_url`](../helpers.md#get_video_stream_url)

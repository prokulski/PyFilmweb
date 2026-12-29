[API Reference](../index.md) / [films](index.md) / **get_web_video_sources**

# `films.get_web_video_sources`

Bezpośrednie źródła wideo (MP4 / WebM) z CDN.

```python
# sync
client.films.get_web_video_sources(video_id: int) -> list[WebVideoSource]

# async
await client.films.get_web_video_sources(video_id: int) -> list[WebVideoSource]
```

**Endpoint:** `GET /webVideo/{video_id}/sources`

Każdy `WebVideoSource` udostępnia rozdzielczość (`height`), `mime_type` oraz gotowy URL w `stream_url`.

## Parametry

| Parametr | Typ | Domyślnie | Opis |
|---|---|---|---|
| `video_id` | `int` | *wymagany* | ID wideo w Filmweb (z `get_videos`). |

## Zwracana wartość

Typ: `list[WebVideoSource]` — pełna dokumentacja modeli: [`WebVideoSource`](../models/film.md#webvideosource).

### Pola `WebVideoSource`

| Pole | Typ | Alias JSON | Domyślnie |
|---|---|---|---|
| `path` | `str` | auto (camelCase) | *wymagane* |
| `mime_type` | `str \| None` | `mimeType` | `None` |
| `height` | `int \| None` | auto (camelCase) | `None` |

**Właściwości i metody pochodne:**

- `stream_url` — `str | None` (`@computed_field`) — pełny URL strumienia CDN.

## Przykład

```python
with FilmwebClient() as client:
    for src in client.films.get_web_video_sources(video_id):
        print(f"{src.height}p ({src.mime_type}): {src.stream_url}")
```

## Zobacz też

- [`films.get_videos`](get_videos.md)
- [`get_video_stream_url`](../helpers.md#get_video_stream_url)

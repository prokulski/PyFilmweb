[API Reference](../index.md) / [films](index.md) / **get_web_video_sources**

# `films.get_web_video_sources`

Bezpośrednie źródła wideo (MP4 / HLS) z CDN.

```python
# sync
client.films.get_web_video_sources(video_id: int) -> list[dict[str, Any]]

# async
await client.films.get_web_video_sources(video_id: int) -> list[dict[str, Any]]
```

**Endpoint:** `GET /webVideo/{video_id}/sources`

Przyjmuje ID materiału wideo (np. z `get_videos`).

## Parametry

| Parametr | Typ | Domyślnie | Opis |
|---|---|---|---|
| `video_id` | `int` | *wymagany* | ID wideo w Filmweb. |

## Zwracana wartość

Typ: `list[dict[str, Any]]`

## Przykład

```python
with FilmwebClient() as client:
    sources = client.films.get_web_video_sources(video_id)
    print(sources)
```

## Zobacz też

- [`films.get_videos`](get_videos.md)
- [`get_video_stream_url`](../helpers.md#get_video_stream_url)

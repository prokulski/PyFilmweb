[API Reference](../index.md) / [films](index.md) / **get_videos**

# `films.get_videos`

Zwiastuny, teasery i materiały wideo filmu.

```python
# sync
client.films.get_videos(film_id: int) -> list[dict[str, Any]]

# async
await client.films.get_videos(film_id: int) -> list[dict[str, Any]]
```

**Endpoint:** `GET /film/{film_id}/videos`

Zwraca surową listę materiałów wideo. ID wideo możesz przekazać do `get_web_video_sources(video_id)`, aby uzyskać bezpośrednie linki MP4/HLS.

## Parametry

| Parametr | Typ | Domyślnie | Opis |
|---|---|---|---|
| `film_id` | `int` | *wymagany* | ID filmu w Filmweb. |

## Zwracana wartość

Typ: `list[dict[str, Any]]`

## Przykład

```python
with FilmwebClient() as client:
    videos = client.films.get_videos(9509)
    print("Liczba materiałów wideo:", len(videos))
```

## Zobacz też

- [`films.get_web_video_sources`](get_web_video_sources.md)
- [`get_video_stream_url`](../helpers.md#get_video_stream_url)

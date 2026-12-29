[API Reference](../index.md) / [films](index.md) / **get_info**

# `films.get_info`

Podstawowe metadane filmu lub serialu oraz URL plakatu.

```python
# sync
client.films.get_info(film_id: int) -> FilmInfo

# async
await client.films.get_info(film_id: int) -> FilmInfo
```

**Endpoint:** `GET /title/{film_id}/info`

Użyj tej metody, gdy potrzebujesz polskiego i oryginalnego tytułu, roku produkcji, typu (`film`/`serial`) lub gotowego adresu plakatu (`poster_url`).

## Parametry

| Parametr | Typ | Domyślnie | Opis |
|---|---|---|---|
| `film_id` | `int` | *wymagany* | ID filmu lub serialu w Filmweb (np. `1211`). |

## Zwracana wartość

Typ: `FilmInfo` — pełna dokumentacja modeli: [`FilmInfo`](../models/film.md#filminfo).

### Pola `FilmInfo`

| Pole | Typ | Alias JSON | Domyślnie |
|---|---|---|---|
| `id` | `int` | auto (camelCase) | *wymagane* |
| `title` | `str \| None` | auto (camelCase) | `None` |
| `original_title` | `str \| None` | `originalTitle` | `None` |
| `year` | `int \| None` | auto (camelCase) | `None` |
| `type` | `str \| None` | auto (camelCase) | `None` |
| `sub_type` | `str \| None` | `subType` | `None` |
| `poster_path` | `str \| None` | `posterPath` | `None` |

**Właściwości i metody pochodne:**

- `poster_url` — `str | None` (`@computed_field`) — pełny URL plakatu w CDN (`size=3`).

## Przykład

```python
with FilmwebClient() as client:
    info = client.films.get_info(1211)
    print(f"{info.title} ({info.year}) — {info.original_title}")
    print("Plakat:", info.poster_url)
```

## Zobacz też

- [`films.get_preview`](get_preview.md)
- [`films.get_description`](get_description.md)
- [`films.get_dates`](get_dates.md)

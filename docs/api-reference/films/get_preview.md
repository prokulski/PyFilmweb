[API Reference](../index.md) / [films](index.md) / **get_preview**

# `films.get_preview`

Kraj produkcji, gatunki, czas trwania i rozszerzony podgląd filmu.

```python
# sync
client.films.get_preview(film_id: int) -> FilmPreview

# async
await client.films.get_preview(film_id: int) -> FilmPreview
```

**Endpoint:** `GET /film/{film_id}/preview`

Zwraca model `FilmPreview` z wygodnymi właściwościami `country_codes`, `genre_names` i `poster_url`.

## Parametry

| Parametr | Typ | Domyślnie | Opis |
|---|---|---|---|
| `film_id` | `int` | *wymagany* | ID filmu w Filmweb. |

## Zwracana wartość

Typ: `FilmPreview` — pełna dokumentacja modeli: [`FilmPreview`](../models/film.md#filmpreview), [`CountryRef`](../models/film.md#countryref), [`Genre`](../models/search.md#genre), [`FilmPoster`](../models/film.md#filmposter), [`FilmPlot`](../models/film.md#filmplot).

### Pola `FilmPreview`

| Pole | Typ | Alias JSON | Domyślnie |
|---|---|---|---|
| `id` | `int \| None` | auto (camelCase) | `None` |
| `title` | `FilmTitleEntry \| None` | auto (camelCase) | `None` |
| `original_title` | `FilmTitleEntry \| None` | `originalTitle` | `None` |
| `year` | `int \| None` | auto (camelCase) | `None` |
| `entity_name` | `str \| None` | `entityName` | `None` |
| `sub_type` | `str \| None` | `subType` | `None` |
| `duration` | `int \| None` | auto (camelCase) | `None` |
| `countries` | `list[CountryRef]` | auto (camelCase) | `list()` |
| `genres` | `list[Genre]` | auto (camelCase) | `list()` |
| `main_cast` | `list[CastMemberRef]` | `mainCast` | `list()` |
| `directors` | `list[CastMemberRef]` | auto (camelCase) | `list()` |
| `plot` | `FilmPlot \| None` | auto (camelCase) | `None` |
| `plot_or_description_synopsis` | `str \| None` | `plotOrDescriptionSynopsis` | `None` |
| `poster` | `FilmPoster \| None` | auto (camelCase) | `None` |
| `cover_photo` | `FilmCoverPhoto \| None` | `coverPhoto` | `None` |
| `site_recommends` | `bool \| None` | `siteRecommends` | `None` |

**Właściwości i metody pochodne:**

- `country_codes` — `list[str]` (`@property`) — kody ISO krajów produkcji.
- `genre_names` — `list[str]` (`@property`) — nazwy gatunków.
- `poster_url` — `str | None` (`@computed_field`) — pełny URL plakatu (`size=3`).

## Przykład

```python
with FilmwebClient() as client:
    prev = client.films.get_preview(1211)
    print(f"Kraj: {', '.join(prev.country_codes)} | Gatunki: {', '.join(prev.genre_names)}")
    print(f"Czas trwania: {prev.duration} min | Plakat: {prev.poster_url}")
```

## Zobacz też

- [`films.get_info`](get_info.md)
- [`films.get_description`](get_description.md)
- [`films.get_genres`](get_genres.md)

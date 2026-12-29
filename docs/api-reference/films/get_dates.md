[API Reference](../index.md) / [films](index.md) / **get_dates**

# `films.get_dates`

Daty premier (światowa, publiczna, polska).

```python
# sync
client.films.get_dates(film_id: int) -> FilmDates

# async
await client.films.get_dates(film_id: int) -> FilmDates
```

**Endpoint:** `GET /film/{film_id}/dates`

Zwraca model `FilmDates`. Każda dostępna data (`ReleaseDate`) udostępnia `as_date -> datetime.date | None`, kod kraju `country`, opcjonalny opis festiwalu i flagę `cinemas_release`.

## Parametry

| Parametr | Typ | Domyślnie | Opis |
|---|---|---|---|
| `film_id` | `int` | *wymagany* | ID filmu w Filmweb. |

## Zwracana wartość

Typ: `FilmDates` — pełna dokumentacja modeli: [`FilmDates`](../models/film.md#filmdates), [`ReleaseDate`](../models/film.md#releasedate).

### Pola `FilmDates`

| Pole | Typ | Alias JSON | Domyślnie |
|---|---|---|---|
| `world_release_date` | `ReleaseDate \| None` | `worldReleaseDate` | `None` |
| `world_public_release_date` | `ReleaseDate \| None` | `worldPublicReleaseDate` | `None` |
| `polish_release_date` | `ReleaseDate \| None` | `polishReleaseDate` | `None` |
| `polish_public_release_date` | `ReleaseDate \| None` | `polishPublicReleaseDate` | `None` |

## Przykład

```python
with FilmwebClient() as client:
    dates = client.films.get_dates(1211)
    if dates.world_release_date:
        print("Premiera światowa:", dates.world_release_date.as_date, dates.world_release_date.country)
```

## Zobacz też

- [`films.get_info`](get_info.md)
- [`films.get_cinema_premieres`](get_cinema_premieres.md)

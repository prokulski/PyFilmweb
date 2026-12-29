[API Reference](../index.md) / [films](index.md) / **get_serial_seasons**

# `films.get_serial_seasons`

Lista sezonów serialu.

```python
# sync
client.films.get_serial_seasons(serial_id: int) -> list[SerialSeason]

# async
await client.films.get_serial_seasons(serial_id: int) -> list[SerialSeason]
```

**Endpoint:** `GET /serial/{serial_id}/seasons`

Każdy `SerialSeason` zawiera numer sezonu, lata emisji, plakat oraz datę premiery pierwszego odcinka (`first_episode_air_date.as_date`).

## Parametry

| Parametr | Typ | Domyślnie | Opis |
|---|---|---|---|
| `serial_id` | `int` | *wymagany* | ID serialu w Filmweb. |

## Zwracana wartość

Typ: `list[SerialSeason]` — pełna dokumentacja modeli: [`SerialSeason`](../models/film.md#serialseason), [`EpisodeAirDate`](../models/film.md#episodeairdate), [`FilmPoster`](../models/film.md#filmposter).

### Pola `SerialSeason`

| Pole | Typ | Alias JSON | Domyślnie |
|---|---|---|---|
| `id` | `int` | auto (camelCase) | *wymagane* |
| `film` | `int \| None` | auto (camelCase) | `None` |
| `season_number` | `int \| None` | `seasonNumber` | `None` |
| `year_start` | `int \| None` | `yearStart` | `None` |
| `year_end` | `int \| None` | `yearEnd` | `None` |
| `poster` | `FilmPoster \| None` | auto (camelCase) | `None` |
| `first_episode_air_date` | `EpisodeAirDate \| None` | `firstEpisodeAirDate` | `None` |
| `world_first_episode_air_date` | `EpisodeAirDate \| None` | `worldFirstEpisodeAirDate` | `None` |
| `photo` | `FilmPhoto \| None` | auto (camelCase) | `None` |
| `title_key` | `str \| None` | `titleKey` | `None` |

## Przykład

```python
with FilmwebClient() as client:
    for s in client.films.get_serial_seasons(430668):
        air = s.first_episode_air_date.as_date if s.first_episode_air_date else None
        print(f"Sezon {s.season_number} ({s.year_start}-{s.year_end}), premiera: {air}")
```

## Zobacz też

- [`films.get_serial_season_rating`](get_serial_season_rating.md)
- [`search.serials`](../search/serials.md)

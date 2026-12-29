[API Reference](../index.md) / [models](index.md) / **cinema**

# Kina i seanse

Modele odpowiedzi dla `client.cinema`.

## Modele w tym module

| Model | Opis |
|---|---|
| [`NearbyCinema`](#nearbycinema) | Kino zwrócone przez `/geoip/cinema`. |
| [`CinemaSummary`](#cinemasummary) | Kino na liście miasta (`/city/{cityId}/cinemas`). |
| [`CinemaInfo`](#cinemainfo) | Szczegóły kina (`/cinema/{cinemaId}/info`); akceptuje `lat`/`latitude` i `lon`/`longitude`. |
| [`FilmCinema`](#filmcinema) | Kino grające dany film wraz z listą dat. |
| [`FilmCinemasInCity`](#filmcinemasincity) | Odpowiedź `/film/{id}/cinemas/city/{cityId}`. |
| [`Seance`](#seance) | Pojedynczy seans w kinie z godzinami, napisami/dubbingiem i linkami do biletów. |

## `NearbyCinema`

Kino zwrócone przez `/geoip/cinema`.

| Pole | Typ | Alias JSON | Domyślnie |
|---|---|---|---|
| `id` | `int` | auto (camelCase) | *wymagane* |
| `city` | `int` | auto (camelCase) | *wymagane* |
| `distance` | `float \| None` | auto (camelCase) | `None` |
| `iso_code` | `str \| None` | `isoCode` | `None` |

## `CinemaSummary`

Kino na liście miasta (`/city/{cityId}/cinemas`).

| Pole | Typ | Alias JSON | Domyślnie |
|---|---|---|---|
| `id` | `int` | auto (camelCase) | *wymagane* |
| `name` | `str` | auto (camelCase) | *wymagane* |
| `latitude` | `float \| None` | auto (camelCase) | `None` |
| `longitude` | `float \| None` | auto (camelCase) | `None` |
| `multiplex` | `str \| None` | auto (camelCase) | `None` |

## `CinemaInfo`

Szczegóły kina (`/cinema/{cinemaId}/info`); akceptuje `lat`/`latitude` i `lon`/`longitude`.

| Pole | Typ | Alias JSON | Domyślnie |
|---|---|---|---|
| `name` | `str` | auto (camelCase) | *wymagane* |
| `city` | `str \| None` | auto (camelCase) | `None` |
| `street` | `str \| None` | auto (camelCase) | `None` |
| `city_id` | `int \| None` | `cityId` | `None` |
| `lat` | `float \| None` | `lat` / `latitude` | `None` |
| `lon` | `float \| None` | `lon` / `longitude` | `None` |

## `FilmCinema`

Kino grające dany film wraz z listą dat.

| Pole | Typ | Alias JSON | Domyślnie |
|---|---|---|---|
| `id` | `int` | auto (camelCase) | *wymagane* |
| `name` | `str` | auto (camelCase) | *wymagane* |
| `city` | `int \| None` | auto (camelCase) | `None` |
| `dates` | `list[str]` | auto (camelCase) | `list()` |
| `latitude` | `float \| None` | auto (camelCase) | `None` |
| `longitude` | `float \| None` | auto (camelCase) | `None` |
| `multiplex` | `str \| None` | auto (camelCase) | `None` |

## `FilmCinemasInCity`

Odpowiedź `/film/{id}/cinemas/city/{cityId}`.

| Pole | Typ | Alias JSON | Domyślnie |
|---|---|---|---|
| `cinemas` | `list[FilmCinema]` | auto (camelCase) | `list()` |

## `Seance`

Pojedynczy seans w kinie z godzinami, napisami/dubbingiem i linkami do biletów.

| Pole | Typ | Alias JSON | Domyślnie |
|---|---|---|---|
| `film` | `int \| None` | auto (camelCase) | `None` |
| `date` | `str \| None` | auto (camelCase) | `None` |
| `hours` | `str \| None` | auto (camelCase) | `None` |
| `subtitles` | `str \| None` | auto (camelCase) | `None` |
| `dubbing` | `str \| None` | auto (camelCase) | `None` |
| `order_links` | `dict[str, str]` | `orderLinks` | `dict()` |

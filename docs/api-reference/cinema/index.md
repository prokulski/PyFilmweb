[API Reference](../index.md) / **cinema**

# `cinema — kina i repertuar`

Metody dostępne pod `client.cinema` (`CinemaService` / `AsyncCinemaService`). Parametr `on_date` przyjmuje `datetime.date`, string `YYYY-MM-DD` lub `None` (dzisiejsza data).

> W `AsyncFilmwebClient` każda poniższa metoda ma identyczne parametry i zwracany typ, lecz wymaga `await`.

## Kina

| Metoda | Opis | Zwraca | Endpoint |
|---|---|---|---|
| [`get_nearby_geoip`](get_nearby_geoip.md) | Najbliższe kina wg IP serwera wykonującego żądanie do Filmweb. | `list[`[`NearbyCinema`](../models/cinema.md#nearbycinema)`]` | `GET /geoip/cinema` |
| [`get_nearby_lonlat`](get_nearby_lonlat.md) | Najbliższe kina dla wskazanych współrzędnych (`lon`, `lat`). | `list[`[`NearbyCinema`](../models/cinema.md#nearbycinema)`]` | `GET /geoip/cinema?latitude={lat}&longitude={lon}` |
| [`get_in_city`](get_in_city.md) | Lista kin w wybranym mieście. | `list[`[`CinemaSummary`](../models/cinema.md#cinemasummary)`]` | `GET /city/{city_id}/cinemas` |
| [`get_info`](get_info.md) | Szczegóły kina: adres i współrzędne geograficzne. | [`CinemaInfo`](../models/cinema.md#cinemainfo) | `GET /cinema/{cinema_id}/info` |

## Repertuar i seanse

| Metoda | Opis | Zwraca | Endpoint |
|---|---|---|---|
| [`get_seances`](get_seances.md) | Pełny repertuar kina na wybrany dzień. | `list[`[`Seance`](../models/cinema.md#seance)`]` | `GET /cinema/{cinema_id}/seances?date=YYYY-MM-DD` |
| [`get_film_cinemas_in_city`](get_film_cinemas_in_city.md) | Kina w mieście grające dany film wraz z dostępnymi datami. | [`FilmCinemasInCity`](../models/cinema.md#filmcinemasincity) | `GET /film/{film_id}/cinemas/city/{city_id}` |
| [`get_film_seances`](get_film_seances.md) | Dokładne godziny seansów filmu w kinie i linki do zakupu biletów. | `list[`[`Seance`](../models/cinema.md#seance)`]` | `GET /film/{film_id}/cinemas/{cinema_id}/seances?date=YYYY-MM-DD` |

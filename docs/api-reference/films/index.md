[API Reference](../index.md) / **films**

# `films — filmy, seriale, oceny i rankingi`

Metody dostępne pod `client.films` (`FilmsService` / `AsyncFilmsService`).

> W `AsyncFilmwebClient` każda poniższa metoda ma identyczne parametry i zwracany typ, lecz wymaga `await`.

## Metadane, opis, daty i liczniki

| Metoda | Opis | Zwraca | Endpoint |
|---|---|---|---|
| [`get_info`](get_info.md) | Podstawowe metadane filmu lub serialu oraz URL plakatu. | [`FilmInfo`](../models/film.md#filminfo) | `GET /title/{film_id}/info` |
| [`get_preview`](get_preview.md) | Kraj produkcji, gatunki, czas trwania i rozszerzony podgląd filmu. | [`FilmPreview`](../models/film.md#filmpreview) | `GET /film/{film_id}/preview` |
| [`get_description`](get_description.md) | Główny opis fabuły wraz z czyszczeniem znaczników `[person=...]` / `[film=...]`. | [`FilmDescription`](../models/film.md#filmdescription) \| `None` | `GET /film/{film_id}/description` |
| [`get_dates`](get_dates.md) | Daty premier (światowa, publiczna, polska). | [`FilmDates`](../models/film.md#filmdates) | `GET /film/{film_id}/dates` |
| [`get_counters`](get_counters.md) | Liczniki nagród, nominacji, zdjęć, plakatów, zwiastunów i ról. | [`FilmCounters`](../models/film.md#filmcounters) | `GET /film/{film_id}/counters` |
| [`get_box_office`](get_box_office.md) | Budżet produkcji i wpływy kasowe (USA, świat, rankingi). | [`BoxOffice`](../models/film.md#boxoffice) \| `None` | `GET /film/{film_id}/box-office` |

## Oceny społeczności i krytyków

| Metoda | Opis | Zwraca | Endpoint |
|---|---|---|---|
| [`get_rating`](get_rating.md) | Ocena społeczności, liczba głosów, „chcę zobaczyć” i rozkład 1–10. | [`FilmRating`](../models/film.md#filmrating) | `GET /film/{film_id}/rating` |
| [`get_critics_rating`](get_critics_rating.md) | Liczba ocen krytyków i ich średnia ocena. | [`CriticsRating`](../models/film.md#criticsrating) | `GET /film/{film_id}/critics/rating` |
| [`get_critics_ids`](get_critics_ids.md) | Lista ID użytkowników-krytyków powiązanych z filmem. | `list[int]` | `GET /film/{film_id}/critics` |

## Twórcy, obsada i postacie

| Metoda | Opis | Zwraca | Endpoint |
|---|---|---|---|
| [`get_roles`](get_roles.md) | Twórcy i obsada dla wskazanej profesji (reżyser, scenariusz, zdjęcia, aktorzy, głosy...). | `list[`[`FilmRole`](../models/film.md#filmrole)`]` | `GET /film/{film_id}/roles/{profession}` |
| [`get_actor_characters`](get_actor_characters.md) | Nazwy postaci powiązane z ID ról aktorskich. | `list[`[`ActorCharacters`](../models/film.md#actorcharacters)`]` | `GET /film/{film_id}/role/actors/characters` |
| [`get_top_roles`](get_top_roles.md) | Główne, najlepiej oceniane role aktorskie w filmie. | `list[`[`TopRole`](../models/film.md#toprole)`]` | `GET /film/{film_id}/top-roles` |

## Media, ciekawostki i forum

| Metoda | Opis | Zwraca | Endpoint |
|---|---|---|---|
| [`get_videos`](get_videos.md) | Zwiastuny, teasery i materiały wideo filmu. | `list[`[`FilmVideo`](../models/film.md#filmvideo)`]` | `GET /film/{film_id}/videos` |
| [`get_web_video_sources`](get_web_video_sources.md) | Bezpośrednie źródła wideo (MP4 / WebM) z CDN. | `list[`[`WebVideoSource`](../models/film.md#webvideosource)`]` | `GET /webVideo/{video_id}/sources` |
| [`get_photos`](get_photos.md) | Kadry i zdjęcia z galerii filmu. | `list[`[`FilmPhoto`](../models/film.md#filmphoto)`]` | `GET /film/{film_id}/photos` |
| [`get_curiosities`](get_curiosities.md) | Ciekawostki z planu i produkcji filmu. | `list[`[`FilmCuriosity`](../models/film.md#filmcuriosity)`]` | `GET /film/{film_id}/curiosities` |
| [`get_forum_topics`](get_forum_topics.md) | Lista aktywnych wątków dyskusji z forum filmu. | `list[`[`ForumTopic`](../models/film.md#forumtopic)`]` | `HTML GET /film/{slug}/discussion` |

## Seriale

| Metoda | Opis | Zwraca | Endpoint |
|---|---|---|---|
| [`get_serial_seasons`](get_serial_seasons.md) | Lista sezonów serialu. | `list[`[`SerialSeason`](../models/film.md#serialseason)`]` | `GET /serial/{serial_id}/seasons` |
| [`get_serial_season_rating`](get_serial_season_rating.md) | Ocena społeczności i rozkład głosów dla konkretnego sezonu serialu. | [`FilmRating`](../models/film.md#filmrating) | `GET /serial/{serial_id}/season/{season_number}/rating` |

## Odkrywanie, festiwale i słowniki

| Metoda | Opis | Zwraca | Endpoint |
|---|---|---|---|
| [`get_festivals`](get_festivals.md) | Lista festiwali filmowych i organizacji przyznających nagrody. | `list[`[`Festival`](../models/film.md#festival)`]` | `GET /awards/festivals` |
| [`get_cinema_premieres`](get_cinema_premieres.md) | Kalendarz premier kinowych posortowany chronologicznie. | `list[`[`CinemaPremiereDay`](../models/film.md#cinemapremiereday)`]` | `GET /film/premieres/cinema` |
| [`get_popular_in_cinema`](get_popular_in_cinema.md) | ID filmów aktualnie najpopularniejszych w kinach. | `list[int]` | `GET /film/popular/in-cinema` |
| [`get_most_anticipated`](get_most_anticipated.md) | Ranking filmów z największą liczbą głosów „chcę zobaczyć”. | `list[`[`MostAnticipatedFilm`](../models/film.md#mostanticipatedfilm)`]` | `GET /ratings/film/most-want-to-see` |
| [`get_genres`](get_genres.md) | Słownik wszystkich gatunków filmowych. | `list[`[`Genre`](../models/search.md#genre)`]` | `GET /genres` |

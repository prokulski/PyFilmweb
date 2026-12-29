# Referencja API — PyFilmWeb

Kompletny indeks wszystkich klas, serwisów, metod, modeli Pydantic, helperów i wyjątków pakietu `pyfilmweb`.

## Sekcje

| Sekcja | Zawartość |
|---|---|
| [Klienci i konfiguracja](client.md) | `FilmwebClient`, `AsyncFilmwebClient`, `ClientConfig`, `Profession`, `VodItemType`, wyjątki |
| [Helpery CDN i parser znaczników](helpers.md) | `get_poster_url`, `get_person_photo_url`, `get_photo_url`, `get_video_stream_url`, `parse_markup`, `strip_markup` |
| [Modele Pydantic (`models/`)](models/index.md) | Indeks wszystkich 65 modeli danych z polami, aliasami JSON i właściwościami pochodnymi |
| [`client.films`](films/index.md) | Filmy, seriale, oceny i rankingi (24 metody) |
| [`client.persons`](persons/index.md) | Osoby i twórcy (7 metod) |
| [`client.cinema`](cinema/index.md) | Kina i repertuar (7 metod) |
| [`client.vod`](vod/index.md) | Platformy i oferty VOD (4 metody) |
| [`client.tv`](tv/index.md) | Kanały i program telewizyjny (3 metody) |
| [`client.search`](search/index.md) | Wyszukiwarka (5 metod) |

## Szybki indeks wszystkich metod

| Metoda | Opis | Zwraca |
|---|---|---|
| [`cinema.get_film_cinemas_in_city`](cinema/get_film_cinemas_in_city.md) | Kina w mieście grające dany film wraz z dostępnymi datami. | [`FilmCinemasInCity`](models/cinema.md#filmcinemasincity) |
| [`cinema.get_film_seances`](cinema/get_film_seances.md) | Dokładne godziny seansów filmu w kinie i linki do zakupu biletów. | `list[`[`Seance`](models/cinema.md#seance)`]` |
| [`cinema.get_in_city`](cinema/get_in_city.md) | Lista kin w wybranym mieście. | `list[`[`CinemaSummary`](models/cinema.md#cinemasummary)`]` |
| [`cinema.get_info`](cinema/get_info.md) | Szczegóły kina: adres i współrzędne geograficzne. | [`CinemaInfo`](models/cinema.md#cinemainfo) |
| [`cinema.get_nearby_geoip`](cinema/get_nearby_geoip.md) | Najbliższe kina wg IP serwera wykonującego żądanie do Filmweb. | `list[`[`NearbyCinema`](models/cinema.md#nearbycinema)`]` |
| [`cinema.get_nearby_lonlat`](cinema/get_nearby_lonlat.md) | Najbliższe kina dla wskazanych współrzędnych (`lon`, `lat`). | `list[`[`NearbyCinema`](models/cinema.md#nearbycinema)`]` |
| [`cinema.get_seances`](cinema/get_seances.md) | Pełny repertuar kina na wybrany dzień. | `list[`[`Seance`](models/cinema.md#seance)`]` |
| [`films.get_actor_characters`](films/get_actor_characters.md) | Nazwy postaci powiązane z ID ról aktorskich. | `list[`[`ActorCharacters`](models/film.md#actorcharacters)`]` |
| [`films.get_box_office`](films/get_box_office.md) | Budżet produkcji i wpływy kasowe (USA, świat, rankingi). | [`BoxOffice`](models/film.md#boxoffice) \| `None` |
| [`films.get_cinema_premieres`](films/get_cinema_premieres.md) | Kalendarz premier kinowych posortowany chronologicznie. | `list[`[`CinemaPremiereDay`](models/film.md#cinemapremiereday)`]` |
| [`films.get_counters`](films/get_counters.md) | Liczniki nagród, nominacji, zdjęć, plakatów, zwiastunów i ról. | [`FilmCounters`](models/film.md#filmcounters) |
| [`films.get_critics_ids`](films/get_critics_ids.md) | Lista ID użytkowników-krytyków powiązanych z filmem. | `list[int]` |
| [`films.get_critics_rating`](films/get_critics_rating.md) | Liczba ocen krytyków i ich średnia ocena. | [`CriticsRating`](models/film.md#criticsrating) |
| [`films.get_curiosities`](films/get_curiosities.md) | Ciekawostki z planu i produkcji filmu. | `list[`[`FilmCuriosity`](models/film.md#filmcuriosity)`]` |
| [`films.get_dates`](films/get_dates.md) | Daty premier (światowa, publiczna, polska). | [`FilmDates`](models/film.md#filmdates) |
| [`films.get_description`](films/get_description.md) | Główny opis fabuły wraz z czyszczeniem znaczników `[person=...]` / `[film=...]`. | [`FilmDescription`](models/film.md#filmdescription) \| `None` |
| [`films.get_festivals`](films/get_festivals.md) | Lista festiwali filmowych i organizacji przyznających nagrody. | `list[`[`Festival`](models/film.md#festival)`]` |
| [`films.get_forum_topics`](films/get_forum_topics.md) | Lista aktywnych wątków dyskusji z forum filmu. | `list[`[`ForumTopic`](models/film.md#forumtopic)`]` |
| [`films.get_genres`](films/get_genres.md) | Słownik wszystkich gatunków filmowych. | `list[`[`Genre`](models/search.md#genre)`]` |
| [`films.get_info`](films/get_info.md) | Podstawowe metadane filmu lub serialu oraz URL plakatu. | [`FilmInfo`](models/film.md#filminfo) |
| [`films.get_most_anticipated`](films/get_most_anticipated.md) | Ranking filmów z największą liczbą głosów „chcę zobaczyć”. | `list[`[`MostAnticipatedFilm`](models/film.md#mostanticipatedfilm)`]` |
| [`films.get_photos`](films/get_photos.md) | Kadry i zdjęcia z galerii filmu. | `list[`[`FilmPhoto`](models/film.md#filmphoto)`]` |
| [`films.get_popular_in_cinema`](films/get_popular_in_cinema.md) | ID filmów aktualnie najpopularniejszych w kinach. | `list[int]` |
| [`films.get_preview`](films/get_preview.md) | Kraj produkcji, gatunki, czas trwania i rozszerzony podgląd filmu. | [`FilmPreview`](models/film.md#filmpreview) |
| [`films.get_rating`](films/get_rating.md) | Ocena społeczności, liczba głosów, „chcę zobaczyć” i rozkład 1–10. | [`FilmRating`](models/film.md#filmrating) |
| [`films.get_roles`](films/get_roles.md) | Twórcy i obsada dla wskazanej profesji (reżyser, scenariusz, zdjęcia, aktorzy, głosy...). | `list[`[`FilmRole`](models/film.md#filmrole)`]` |
| [`films.get_serial_season_rating`](films/get_serial_season_rating.md) | Ocena społeczności i rozkład głosów dla konkretnego sezonu serialu. | [`FilmRating`](models/film.md#filmrating) |
| [`films.get_serial_seasons`](films/get_serial_seasons.md) | Lista sezonów serialu. | `list[`[`SerialSeason`](models/film.md#serialseason)`]` |
| [`films.get_top_roles`](films/get_top_roles.md) | Główne, najlepiej oceniane role aktorskie w filmie. | `list[`[`TopRole`](models/film.md#toprole)`]` |
| [`films.get_videos`](films/get_videos.md) | Zwiastuny, teasery i materiały wideo filmu. | `list[`[`FilmVideo`](models/film.md#filmvideo)`]` |
| [`films.get_web_video_sources`](films/get_web_video_sources.md) | Bezpośrednie źródła wideo (MP4 / WebM) z CDN. | `list[`[`WebVideoSource`](models/film.md#webvideosource)`]` |
| [`persons.get_awards`](persons/get_awards.md) | Lista nagród i nominacji osoby. | `list[`[`PersonAward`](models/person.md#personaward)`]` |
| [`persons.get_biographies`](persons/get_biographies.md) | Pełne biografie osoby (z gotowym czyszczeniem znaczników). | `list[`[`PersonBiography`](models/person.md#personbiography)`]` |
| [`persons.get_counters`](persons/get_counters.md) | Liczniki ról, nagród, zdjęć i biografii osoby. | [`PersonCounters`](models/person.md#personcounters) |
| [`persons.get_info`](persons/get_info.md) | Podstawowe dane osoby i URL zdjęcia profilowego. | [`PersonInfo`](models/person.md#personinfo) |
| [`persons.get_preview`](persons/get_preview.md) | Data i miejsce urodzenia, główny zawód i znane filmy. | [`PersonPreview`](models/person.md#personpreview) |
| [`persons.get_role_ratings`](persons/get_role_ratings.md) | Oceny i liczba głosów filmów z filmografii twórcy. | `list[`[`PersonRoleRating`](models/person.md#personrolerating)`]` |
| [`persons.get_roles`](persons/get_roles.md) | Filmografia osoby w ramach wskazanej profesji. | `list[`[`PersonRole`](models/person.md#personrole)`]` |
| [`search.all`](search/all.md) | Globalne wyszukiwanie we wszystkich kategoriach z licznikami. | [`SearchResponse`](models/search.md#searchresponse) |
| [`search.films`](search/films.md) | Wyszukiwanie wyłącznie filmów. | [`SearchCategoryResponse`](models/search.md#searchcategoryresponse) |
| [`search.live`](search/live.md) | Szybkie wyszukiwanie / autocomplete z główną obsadą. | [`SearchCategoryResponse`](models/search.md#searchcategoryresponse) |
| [`search.persons`](search/persons.md) | Wyszukiwanie wyłącznie osób (aktorzy, reżyserzy, ekipa). | [`SearchCategoryResponse`](models/search.md#searchcategoryresponse) |
| [`search.serials`](search/serials.md) | Wyszukiwanie wyłącznie seriali. | [`SearchCategoryResponse`](models/search.md#searchcategoryresponse) |
| [`tv.get_channels`](tv/get_channels.md) | Lista wszystkich kanałów telewizyjnych w bazie Filmweb. | `list[`[`TvChannel`](models/tv.md#tvchannel)`]` |
| [`tv.get_guide`](tv/get_guide.md) | Pełny program telewizyjny stacji na wybrany dzień. | `list[`[`TvProgram`](models/tv.md#tvprogram)`]` |
| [`tv.get_popular_channels`](tv/get_popular_channels.md) | Lista najpopularniejszych kanałów telewizyjnych. | `list[`[`TvChannel`](models/tv.md#tvchannel)`]` |
| [`vod.get_film_offers`](vod/get_film_offers.md) | Gdzie obejrzeć film (platformy, linki, ceny wypożyczenia/zakupu). | `list[`[`VodOffer`](models/vod.md#vodoffer)`]` |
| [`vod.get_original_releases`](vod/get_original_releases.md) | Kalendarz premier własnych platform VOD (np. Netflix Originals). | `list[`[`VodOriginalRelease`](models/vod.md#vodoriginalrelease)`]` |
| [`vod.get_providers`](vod/get_providers.md) | Lista wszystkich obsługiwanych platform VOD w kraju. | `list[`[`VodProvider`](models/vod.md#vodprovider)`]` |
| [`vod.get_top`](vod/get_top.md) | Najpopularniejsze i najbardziej oczekiwane tytuły VOD w oknie dat. | `list[`[`VodTopItem`](models/vod.md#vodtopitem)`]` |

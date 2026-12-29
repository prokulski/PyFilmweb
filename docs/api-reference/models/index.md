[API Reference](../index.md) / **models**

# Modele danych (Pydantic v2)

Wszystkie modele dziedziczą po [`FilmwebModel`](base.md#filmwebmodel) (`alias_generator=to_camel`, `populate_by_name=True`, `extra="ignore"`, `frozen=True`).

## Spis grup modeli

| Grupa | Modele | Opis |
|---|---|---|
| [Bazowe i znaczniki](base.md) | [`FilmwebModel`](base.md#filmwebmodel), [`MarkupEntity`](base.md#markupentity), [`ParsedText`](base.md#parsedtext) | Wspólna klasa bazowa modeli Pydantic, helper dat `YYYYMMDD` oraz modele parsera znaczników Filmweb. |
| [Filmy, oceny, media i forum](film.md) | [`FilmInfo`](film.md#filminfo), [`FilmTitleEntry`](film.md#filmtitleentry), [`FilmPlot`](film.md#filmplot), [`FilmPoster`](film.md#filmposter), [`FilmPhoto`](film.md#filmphoto), [`FilmCoverPhoto`](film.md#filmcoverphoto), [`CountryRef`](film.md#countryref), [`FilmPreview`](film.md#filmpreview), [`FilmDescription`](film.md#filmdescription), [`FilmRating`](film.md#filmrating), [`CriticsRating`](film.md#criticsrating), [`ReleaseDate`](film.md#releasedate), [`FilmDates`](film.md#filmdates), [`FilmCounters`](film.md#filmcounters), [`FilmRole`](film.md#filmrole), [`CharacterName`](film.md#charactername), [`RoleCharacter`](film.md#rolecharacter), [`ActorCharacters`](film.md#actorcharacters), [`TopRole`](film.md#toprole), [`FilmVideo`](film.md#filmvideo), [`WebVideoSource`](film.md#webvideosource), [`FilmCuriosity`](film.md#filmcuriosity), [`EpisodeAirDate`](film.md#episodeairdate), [`SerialSeason`](film.md#serialseason), [`Festival`](film.md#festival), [`BoxOffice`](film.md#boxoffice), [`CinemaPremiereDay`](film.md#cinemapremiereday), [`MostAnticipatedFilm`](film.md#mostanticipatedfilm), [`ForumTopic`](film.md#forumtopic) | Modele odpowiedzi dla `client.films`. |
| [Osoby i twórcy](person.md) | [`PersonPoster`](person.md#personposter), [`PersonInfo`](person.md#personinfo), [`PersonPreviewInfo`](person.md#personpreviewinfo), [`Birthplace`](person.md#birthplace), [`PersonPreview`](person.md#personpreview), [`PersonBiography`](person.md#personbiography), [`AwardCategory`](person.md#awardcategory), [`AwardRef`](person.md#awardref), [`AwardOrganization`](person.md#awardorganization), [`PersonAward`](person.md#personaward), [`PersonCounters`](person.md#personcounters), [`PersonRole`](person.md#personrole), [`PersonRoleRating`](person.md#personrolerating) | Modele odpowiedzi dla `client.persons`. |
| [Kina i seanse](cinema.md) | [`NearbyCinema`](cinema.md#nearbycinema), [`CinemaSummary`](cinema.md#cinemasummary), [`CinemaInfo`](cinema.md#cinemainfo), [`FilmCinema`](cinema.md#filmcinema), [`FilmCinemasInCity`](cinema.md#filmcinemasincity), [`Seance`](cinema.md#seance) | Modele odpowiedzi dla `client.cinema`. |
| [VOD](vod.md) | [`VodProvider`](vod.md#vodprovider), [`VodPayment`](vod.md#vodpayment), [`VodOffer`](vod.md#vodoffer), [`VodTopItem`](vod.md#vodtopitem), [`VodOriginalRelease`](vod.md#vodoriginalrelease) | Modele odpowiedzi dla `client.vod`. |
| [Program TV](tv.md) | [`TvChannel`](tv.md#tvchannel), [`TvProgram`](tv.md#tvprogram) | Modele odpowiedzi dla `client.tv`. |
| [Wyszukiwarka i gatunki](search.md) | [`SearchCount`](search.md#searchcount), [`CastMemberRef`](search.md#castmemberref), [`SearchHit`](search.md#searchhit), [`SearchResponse`](search.md#searchresponse), [`SearchCategoryResponse`](search.md#searchcategoryresponse), [`GenreName`](search.md#genrename), [`Genre`](search.md#genre) | Modele odpowiedzi dla `client.search` oraz słownika `client.films.get_genres()`. |

## Pełny indeks alfabetyczny modeli

| Model | Grupa | Opis |
|---|---|---|
| [`ActorCharacters`](film.md#actorcharacters) | [Filmy, oceny, media i forum](film.md) | Postacie grane przez aktora w ramach jednej roli (`/film/{id}/role/actors/characters`). |
| [`AwardCategory`](person.md#awardcategory) | [Osoby i twórcy](person.md) | Kategoria nagrody. |
| [`AwardOrganization`](person.md#awardorganization) | [Osoby i twórcy](person.md) | Organizacja / festiwal przyznający nagrodę. |
| [`AwardRef`](person.md#awardref) | [Osoby i twórcy](person.md) | Statuetka / nazwa nagrody. |
| [`Birthplace`](person.md#birthplace) | [Osoby i twórcy](person.md) | Miejsce urodzenia osoby. |
| [`BoxOffice`](film.md#boxoffice) | [Filmy, oceny, media i forum](film.md) | Budżet produkcji i wpływy kasowe (`/film/{id}/box-office`). |
| [`CastMemberRef`](search.md#castmemberref) | [Wyszukiwarka i gatunki](search.md) | Skrócona referencja do aktora/twórcy w wynikach wyszukiwania. |
| [`CharacterName`](film.md#charactername) | [Filmy, oceny, media i forum](film.md) | Nazwa postaci w danej lokalizacji. |
| [`CinemaInfo`](cinema.md#cinemainfo) | [Kina i seanse](cinema.md) | Szczegóły kina (`/cinema/{cinemaId}/info`); akceptuje `lat`/`latitude` i `lon`/`longitude`. |
| [`CinemaPremiereDay`](film.md#cinemapremiereday) | [Filmy, oceny, media i forum](film.md) | Dzień premier kinowych z listą ID filmów (`/film/premieres/cinema`). |
| [`CinemaSummary`](cinema.md#cinemasummary) | [Kina i seanse](cinema.md) | Kino na liście miasta (`/city/{cityId}/cinemas`). |
| [`CountryRef`](film.md#countryref) | [Filmy, oceny, media i forum](film.md) | Kraj produkcji filmu. |
| [`CriticsRating`](film.md#criticsrating) | [Filmy, oceny, media i forum](film.md) | Zagregowana ocena i liczba ocen krytyków (`/film/{id}/critics/rating`). |
| [`EpisodeAirDate`](film.md#episodeairdate) | [Filmy, oceny, media i forum](film.md) | Data emisji odcinka w sezonie serialu. |
| [`Festival`](film.md#festival) | [Filmy, oceny, media i forum](film.md) | Festiwal filmowy lub organizacja nagród (`/awards/festivals`). |
| [`FilmCinema`](cinema.md#filmcinema) | [Kina i seanse](cinema.md) | Kino grające dany film wraz z listą dat. |
| [`FilmCinemasInCity`](cinema.md#filmcinemasincity) | [Kina i seanse](cinema.md) | Odpowiedź `/film/{id}/cinemas/city/{cityId}`. |
| [`FilmCounters`](film.md#filmcounters) | [Filmy, oceny, media i forum](film.md) | Liczniki nagród, zdjęć, plakatów, wideo i ról (`/film/{id}/counters`). |
| [`FilmCoverPhoto`](film.md#filmcoverphoto) | [Filmy, oceny, media i forum](film.md) | Zdjęcie okładkowe w podglądzie filmu. |
| [`FilmCuriosity`](film.md#filmcuriosity) | [Filmy, oceny, media i forum](film.md) | Ciekawostka o filmie (`/film/{id}/curiosities`). |
| [`FilmDates`](film.md#filmdates) | [Filmy, oceny, media i forum](film.md) | Daty premier filmu (`/film/{id}/dates`). |
| [`FilmDescription`](film.md#filmdescription) | [Filmy, oceny, media i forum](film.md) | Opis fabuły (`/film/{id}/description`) z helperami czyszczenia znaczników. |
| [`FilmInfo`](film.md#filminfo) | [Filmy, oceny, media i forum](film.md) | Podstawowe metadane filmu lub serialu (`/title/{id}/info`). |
| [`FilmPhoto`](film.md#filmphoto) | [Filmy, oceny, media i forum](film.md) | Zdjęcie / kadr z galerii filmu (`/film/{id}/photos`). |
| [`FilmPlot`](film.md#filmplot) | [Filmy, oceny, media i forum](film.md) | Krótki opis (plot) w podglądzie filmu. |
| [`FilmPoster`](film.md#filmposter) | [Filmy, oceny, media i forum](film.md) | Plakat filmu w podglądzie lub sezonie serialu. |
| [`FilmPreview`](film.md#filmpreview) | [Filmy, oceny, media i forum](film.md) | Rozszerzony podgląd filmu (`/film/{id}/preview`). |
| [`FilmRating`](film.md#filmrating) | [Filmy, oceny, media i forum](film.md) | Ocena społeczności i rozkład głosów 1–10 (`/film/{id}/rating`). |
| [`FilmRole`](film.md#filmrole) | [Filmy, oceny, media i forum](film.md) | Pojedyncza rola osoby w filmie (`/film/{id}/roles/{profession}`). |
| [`FilmTitleEntry`](film.md#filmtitleentry) | [Filmy, oceny, media i forum](film.md) | Tytuł filmu w określonym języku/kraju. |
| [`FilmVideo`](film.md#filmvideo) | [Filmy, oceny, media i forum](film.md) | Zwiastun lub materiał wideo filmu (`/film/{id}/videos`). |
| [`FilmwebModel`](base.md#filmwebmodel) | [Bazowe i znaczniki](base.md) | Bazowy model (`alias_generator=to_camel`, `populate_by_name=True`, `extra="ignore"`, `frozen=True`). |
| [`ForumTopic`](film.md#forumtopic) | [Filmy, oceny, media i forum](film.md) | Wątek dyskusji z forum filmu sparsowany z HTML. |
| [`Genre`](search.md#genre) | [Wyszukiwarka i gatunki](search.md) | Pozycja słownika gatunków (`/genres`). |
| [`GenreName`](search.md#genrename) | [Wyszukiwarka i gatunki](search.md) | Nazwa gatunku filmowego. |
| [`MarkupEntity`](base.md#markupentity) | [Bazowe i znaczniki](base.md) | Encja referencyjna wyodrębniona ze znacznika `[typ=id]etykieta[/typ]`. |
| [`MostAnticipatedFilm`](film.md#mostanticipatedfilm) | [Filmy, oceny, media i forum](film.md) | Pozycja w rankingu najbardziej oczekiwanych filmów. |
| [`NearbyCinema`](cinema.md#nearbycinema) | [Kina i seanse](cinema.md) | Kino zwrócone przez `/geoip/cinema`. |
| [`ParsedText`](base.md#parsedtext) | [Bazowe i znaczniki](base.md) | Tekst oczyszczony ze znaczników wraz z listą znalezionych `MarkupEntity`. |
| [`PersonAward`](person.md#personaward) | [Osoby i twórcy](person.md) | Nagroda lub nominacja osoby (`/person/{id}/awards`). |
| [`PersonBiography`](person.md#personbiography) | [Osoby i twórcy](person.md) | Biografia osoby (`/person/{id}/biographies`). |
| [`PersonCounters`](person.md#personcounters) | [Osoby i twórcy](person.md) | Liczniki zasobów osoby (`/person/{id}/counters`). |
| [`PersonInfo`](person.md#personinfo) | [Osoby i twórcy](person.md) | Podstawowe dane osoby (`/person/{id}/info`). |
| [`PersonPoster`](person.md#personposter) | [Osoby i twórcy](person.md) | Zdjęcie profilowe osoby (ścieżka CDN, źródło, autor). |
| [`PersonPreview`](person.md#personpreview) | [Osoby i twórcy](person.md) | Rozszerzony podgląd osoby (`/person/{id}/preview`). |
| [`PersonPreviewInfo`](person.md#personpreviewinfo) | [Osoby i twórcy](person.md) | Sekcja `info` z datą urodzenia i śmierci. |
| [`PersonRole`](person.md#personrole) | [Osoby i twórcy](person.md) | Pozycja filmografii osoby (`/person/{id}/roles/{profession}`). |
| [`PersonRoleRating`](person.md#personrolerating) | [Osoby i twórcy](person.md) | Ocena filmu w filmografii twórcy (`/person/{id}/roles/{profession}/ratings`). |
| [`ReleaseDate`](film.md#releasedate) | [Filmy, oceny, media i forum](film.md) | Pojedyncza data premiery w `FilmDates`. |
| [`RoleCharacter`](film.md#rolecharacter) | [Filmy, oceny, media i forum](film.md) | Postać przypisana do roli aktorskiej. |
| [`Seance`](cinema.md#seance) | [Kina i seanse](cinema.md) | Pojedynczy seans w kinie z godzinami, napisami/dubbingiem i linkami do biletów. |
| [`SearchCategoryResponse`](search.md#searchcategoryresponse) | [Wyszukiwarka i gatunki](search.md) | Odpowiedź `/live/search`, `/films/search`, `/serials/search`, `/persons/search`. |
| [`SearchCount`](search.md#searchcount) | [Wyszukiwarka i gatunki](search.md) | Liczba wyników wyszukiwania w kategorii. |
| [`SearchHit`](search.md#searchhit) | [Wyszukiwarka i gatunki](search.md) | Pojedyncze trafienie wyszukiwarki. |
| [`SearchResponse`](search.md#searchresponse) | [Wyszukiwarka i gatunki](search.md) | Pełna odpowiedź `/search`. |
| [`SerialSeason`](film.md#serialseason) | [Filmy, oceny, media i forum](film.md) | Sezon serialu (`/serial/{serialId}/seasons`). |
| [`TopRole`](film.md#toprole) | [Filmy, oceny, media i forum](film.md) | Główna, wysoko oceniana rola aktorska (`/film/{id}/top-roles`). |
| [`TvChannel`](tv.md#tvchannel) | [Program TV](tv.md) | Kanał telewizyjny (`/channels`, `/popular-channels`). |
| [`TvProgram`](tv.md#tvprogram) | [Program TV](tv.md) | Pozycja ramówki kanału (`/channels/{channelId}/tv-guide`). |
| [`VodOffer`](vod.md#vodoffer) | [VOD](vod.md) | Dostępność filmu na platformie VOD (`/vod/film/{filmId}/providers/list`). |
| [`VodOriginalRelease`](vod.md#vodoriginalrelease) | [VOD](vod.md) | Premiera oryginalna platformy VOD (`/vod/originals/releases`). |
| [`VodPayment`](vod.md#vodpayment) | [VOD](vod.md) | Opcja cenowa oferty VOD (cena w groszach). |
| [`VodProvider`](vod.md#vodprovider) | [VOD](vod.md) | Platforma VOD (`/vod/providers/list`). |
| [`VodTopItem`](vod.md#vodtopitem) | [VOD](vod.md) | Pozycja w rankingu `/vod/top`. |
| [`WebVideoSource`](film.md#webvideosource) | [Filmy, oceny, media i forum](film.md) | Bezpośredni plik strumienia wideo (`/webVideo/{videoId}/sources`). |

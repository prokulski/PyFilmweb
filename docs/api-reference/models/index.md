[API Reference](../index.md) / **models**

# Modele danych (Pydantic v2)

Wszystkie modele dziedziczą po [`FilmwebModel`](base.md#filmwebmodel) (`alias_generator=to_camel`, `populate_by_name=True`, `extra="ignore"`, `frozen=True`).

## Spis grup modeli

| Grupa | Modele | Opis |
|---|---|---|
| [Bazowe i znaczniki](base.md) | [`FilmwebModel`](base.md#filmwebmodel), [`MarkupEntity`](base.md#markupentity), [`ParsedText`](base.md#parsedtext) | Wspólna klasa bazowa modeli Pydantic, helper dat `YYYYMMDD` oraz modele parsera znaczników Filmweb. |
| [Filmy, oceny i forum](film.md) | [`FilmInfo`](film.md#filminfo), [`FilmDescription`](film.md#filmdescription), [`FilmRating`](film.md#filmrating), [`CriticsRating`](film.md#criticsrating), [`ReleaseDate`](film.md#releasedate), [`FilmDates`](film.md#filmdates), [`FilmCounters`](film.md#filmcounters), [`FilmRole`](film.md#filmrole), [`BoxOffice`](film.md#boxoffice), [`MostAnticipatedFilm`](film.md#mostanticipatedfilm), [`ForumTopic`](film.md#forumtopic) | Modele odpowiedzi dla `client.films`. |
| [Osoby i twórcy](person.md) | [`PersonPoster`](person.md#personposter), [`PersonInfo`](person.md#personinfo), [`PersonPreviewInfo`](person.md#personpreviewinfo), [`Birthplace`](person.md#birthplace), [`PersonPreview`](person.md#personpreview), [`PersonRoleRating`](person.md#personrolerating) | Modele odpowiedzi dla `client.persons`. |
| [Kina i seanse](cinema.md) | [`NearbyCinema`](cinema.md#nearbycinema), [`CinemaSummary`](cinema.md#cinemasummary), [`CinemaInfo`](cinema.md#cinemainfo), [`Seance`](cinema.md#seance) | Modele odpowiedzi dla `client.cinema`. |
| [VOD](vod.md) | [`VodProvider`](vod.md#vodprovider), [`VodPayment`](vod.md#vodpayment), [`VodOffer`](vod.md#vodoffer), [`VodTopItem`](vod.md#vodtopitem), [`VodOriginalRelease`](vod.md#vodoriginalrelease) | Modele odpowiedzi dla `client.vod`. |
| [Program TV](tv.md) | [`TvChannel`](tv.md#tvchannel), [`TvProgram`](tv.md#tvprogram) | Modele odpowiedzi dla `client.tv`. |
| [Wyszukiwarka i gatunki](search.md) | [`SearchCount`](search.md#searchcount), [`CastMemberRef`](search.md#castmemberref), [`SearchHit`](search.md#searchhit), [`SearchResponse`](search.md#searchresponse), [`GenreName`](search.md#genrename), [`Genre`](search.md#genre) | Modele odpowiedzi dla `client.search` oraz słownika `client.films.get_genres()`. |

## Pełny indeks alfabetyczny modeli

| Model | Grupa | Opis |
|---|---|---|
| [`Birthplace`](person.md#birthplace) | [Osoby i twórcy](person.md) | Miejsce urodzenia osoby. |
| [`BoxOffice`](film.md#boxoffice) | [Filmy, oceny i forum](film.md) | Budżet produkcji i wpływy kasowe (`/film/{id}/box-office`). |
| [`CastMemberRef`](search.md#castmemberref) | [Wyszukiwarka i gatunki](search.md) | Skrócona referencja do aktora/twórcy w wynikach wyszukiwania. |
| [`CinemaInfo`](cinema.md#cinemainfo) | [Kina i seanse](cinema.md) | Szczegóły kina (`/cinema/{cinemaId}/info`); akceptuje `lat`/`latitude` i `lon`/`longitude`. |
| [`CinemaSummary`](cinema.md#cinemasummary) | [Kina i seanse](cinema.md) | Kino na liście miasta (`/city/{cityId}/cinemas`). |
| [`CriticsRating`](film.md#criticsrating) | [Filmy, oceny i forum](film.md) | Zagregowana ocena i liczba ocen krytyków (`/film/{id}/critics/rating`). |
| [`FilmCounters`](film.md#filmcounters) | [Filmy, oceny i forum](film.md) | Liczniki nagród, zdjęć, plakatów, wideo i ról (`/film/{id}/counters`). |
| [`FilmDates`](film.md#filmdates) | [Filmy, oceny i forum](film.md) | Daty premier filmu (`/film/{id}/dates`). |
| [`FilmDescription`](film.md#filmdescription) | [Filmy, oceny i forum](film.md) | Opis fabuły (`/film/{id}/description`) z helperami czyszczenia znaczników. |
| [`FilmInfo`](film.md#filminfo) | [Filmy, oceny i forum](film.md) | Podstawowe metadane filmu lub serialu (`/title/{id}/info`). |
| [`FilmRating`](film.md#filmrating) | [Filmy, oceny i forum](film.md) | Ocena społeczności i rozkład głosów 1–10 (`/film/{id}/rating`). |
| [`FilmRole`](film.md#filmrole) | [Filmy, oceny i forum](film.md) | Pojedyncza rola osoby w filmie (`/film/{id}/roles/{profession}`). |
| [`FilmwebModel`](base.md#filmwebmodel) | [Bazowe i znaczniki](base.md) | Bazowy model (`alias_generator=to_camel`, `populate_by_name=True`, `extra="ignore"`, `frozen=True`). |
| [`ForumTopic`](film.md#forumtopic) | [Filmy, oceny i forum](film.md) | Wątek dyskusji z forum filmu sparsowany z HTML. |
| [`Genre`](search.md#genre) | [Wyszukiwarka i gatunki](search.md) | Pozycja słownika gatunków (`/genres`). |
| [`GenreName`](search.md#genrename) | [Wyszukiwarka i gatunki](search.md) | Nazwa gatunku filmowego. |
| [`MarkupEntity`](base.md#markupentity) | [Bazowe i znaczniki](base.md) | Encja referencyjna wyodrębniona ze znacznika `[typ=id]etykieta[/typ]`. |
| [`MostAnticipatedFilm`](film.md#mostanticipatedfilm) | [Filmy, oceny i forum](film.md) | Pozycja w rankingu najbardziej oczekiwanych filmów. |
| [`NearbyCinema`](cinema.md#nearbycinema) | [Kina i seanse](cinema.md) | Kino zwrócone przez `/geoip/cinema`. |
| [`ParsedText`](base.md#parsedtext) | [Bazowe i znaczniki](base.md) | Tekst oczyszczony ze znaczników wraz z listą znalezionych `MarkupEntity`. |
| [`PersonInfo`](person.md#personinfo) | [Osoby i twórcy](person.md) | Podstawowe dane osoby (`/person/{id}/info`). |
| [`PersonPoster`](person.md#personposter) | [Osoby i twórcy](person.md) | Zdjęcie profilowe osoby (ścieżka CDN, źródło, autor). |
| [`PersonPreview`](person.md#personpreview) | [Osoby i twórcy](person.md) | Rozszerzony podgląd osoby (`/person/{id}/preview`). |
| [`PersonPreviewInfo`](person.md#personpreviewinfo) | [Osoby i twórcy](person.md) | Sekcja `info` z datą urodzenia i śmierci. |
| [`PersonRoleRating`](person.md#personrolerating) | [Osoby i twórcy](person.md) | Ocena filmu w filmografii twórcy (`/person/{id}/roles/{profession}/ratings`). |
| [`ReleaseDate`](film.md#releasedate) | [Filmy, oceny i forum](film.md) | Pojedyncza data premiery w `FilmDates`. |
| [`Seance`](cinema.md#seance) | [Kina i seanse](cinema.md) | Pojedynczy seans w kinie z godzinami, napisami/dubbingiem i linkami do biletów. |
| [`SearchCount`](search.md#searchcount) | [Wyszukiwarka i gatunki](search.md) | Liczba wyników wyszukiwania w kategorii. |
| [`SearchHit`](search.md#searchhit) | [Wyszukiwarka i gatunki](search.md) | Pojedyncze trafienie wyszukiwarki. |
| [`SearchResponse`](search.md#searchresponse) | [Wyszukiwarka i gatunki](search.md) | Pełna odpowiedź `/search`. |
| [`TvChannel`](tv.md#tvchannel) | [Program TV](tv.md) | Kanał telewizyjny (`/channels`, `/popular-channels`). |
| [`TvProgram`](tv.md#tvprogram) | [Program TV](tv.md) | Pozycja ramówki kanału (`/channels/{channelId}/tv-guide`). |
| [`VodOffer`](vod.md#vodoffer) | [VOD](vod.md) | Dostępność filmu na platformie VOD (`/vod/film/{filmId}/providers/list`). |
| [`VodOriginalRelease`](vod.md#vodoriginalrelease) | [VOD](vod.md) | Premiera oryginalna platformy VOD (`/vod/originals/releases`). |
| [`VodPayment`](vod.md#vodpayment) | [VOD](vod.md) | Opcja cenowa oferty VOD (cena w groszach). |
| [`VodProvider`](vod.md#vodprovider) | [VOD](vod.md) | Platforma VOD (`/vod/providers/list`). |
| [`VodTopItem`](vod.md#vodtopitem) | [VOD](vod.md) | Pozycja w rankingu `/vod/top`. |

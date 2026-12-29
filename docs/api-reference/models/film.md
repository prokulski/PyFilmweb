[API Reference](../index.md) / [models](index.md) / **film**

# Filmy, oceny, media i forum

Modele odpowiedzi dla `client.films`.

## Modele w tym module

| Model | Opis |
|---|---|
| [`FilmInfo`](#filminfo) | Podstawowe metadane filmu lub serialu (`/title/{id}/info`). |
| [`FilmTitleEntry`](#filmtitleentry) | Tytuł filmu w określonym języku/kraju. |
| [`FilmPlot`](#filmplot) | Krótki opis (plot) w podglądzie filmu. |
| [`FilmPoster`](#filmposter) | Plakat filmu w podglądzie lub sezonie serialu. |
| [`FilmPhoto`](#filmphoto) | Zdjęcie / kadr z galerii filmu (`/film/{id}/photos`). |
| [`FilmCoverPhoto`](#filmcoverphoto) | Zdjęcie okładkowe w podglądzie filmu. |
| [`CountryRef`](#countryref) | Kraj produkcji filmu. |
| [`FilmPreview`](#filmpreview) | Rozszerzony podgląd filmu (`/film/{id}/preview`). |
| [`FilmDescription`](#filmdescription) | Opis fabuły (`/film/{id}/description`) z helperami czyszczenia znaczników. |
| [`FilmRating`](#filmrating) | Ocena społeczności i rozkład głosów 1–10 (`/film/{id}/rating`). |
| [`CriticsRating`](#criticsrating) | Zagregowana ocena i liczba ocen krytyków (`/film/{id}/critics/rating`). |
| [`ReleaseDate`](#releasedate) | Pojedyncza data premiery w `FilmDates`. |
| [`FilmDates`](#filmdates) | Daty premier filmu (`/film/{id}/dates`). |
| [`FilmCounters`](#filmcounters) | Liczniki nagród, zdjęć, plakatów, wideo i ról (`/film/{id}/counters`). |
| [`FilmRole`](#filmrole) | Pojedyncza rola osoby w filmie (`/film/{id}/roles/{profession}`). |
| [`CharacterName`](#charactername) | Nazwa postaci w danej lokalizacji. |
| [`RoleCharacter`](#rolecharacter) | Postać przypisana do roli aktorskiej. |
| [`ActorCharacters`](#actorcharacters) | Postacie grane przez aktora w ramach jednej roli (`/film/{id}/role/actors/characters`). |
| [`TopRole`](#toprole) | Główna, wysoko oceniana rola aktorska (`/film/{id}/top-roles`). |
| [`FilmVideo`](#filmvideo) | Zwiastun lub materiał wideo filmu (`/film/{id}/videos`). |
| [`WebVideoSource`](#webvideosource) | Bezpośredni plik strumienia wideo (`/webVideo/{videoId}/sources`). |
| [`FilmCuriosity`](#filmcuriosity) | Ciekawostka o filmie (`/film/{id}/curiosities`). |
| [`EpisodeAirDate`](#episodeairdate) | Data emisji odcinka w sezonie serialu. |
| [`SerialSeason`](#serialseason) | Sezon serialu (`/serial/{serialId}/seasons`). |
| [`Festival`](#festival) | Festiwal filmowy lub organizacja nagród (`/awards/festivals`). |
| [`BoxOffice`](#boxoffice) | Budżet produkcji i wpływy kasowe (`/film/{id}/box-office`). |
| [`CinemaPremiereDay`](#cinemapremiereday) | Dzień premier kinowych z listą ID filmów (`/film/premieres/cinema`). |
| [`MostAnticipatedFilm`](#mostanticipatedfilm) | Pozycja w rankingu najbardziej oczekiwanych filmów. |
| [`ForumTopic`](#forumtopic) | Wątek dyskusji z forum filmu sparsowany z HTML. |

## `FilmInfo`

Podstawowe metadane filmu lub serialu (`/title/{id}/info`).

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

## `FilmTitleEntry`

Tytuł filmu w określonym języku/kraju.

| Pole | Typ | Alias JSON | Domyślnie |
|---|---|---|---|
| `title` | `str` | auto (camelCase) | *wymagane* |
| `country` | `str \| None` | auto (camelCase) | `None` |
| `lang` | `str \| None` | auto (camelCase) | `None` |
| `original` | `bool \| None` | auto (camelCase) | `None` |

## `FilmPlot`

Krótki opis (plot) w podglądzie filmu.

| Pole | Typ | Alias JSON | Domyślnie |
|---|---|---|---|
| `synopsis` | `str \| None` | auto (camelCase) | `None` |
| `source_type` | `int \| None` | `sourceType` | `None` |
| `author` | `str \| None` | auto (camelCase) | `None` |

## `FilmPoster`

Plakat filmu w podglądzie lub sezonie serialu.

| Pole | Typ | Alias JSON | Domyślnie |
|---|---|---|---|
| `id` | `int \| None` | auto (camelCase) | `None` |
| `lang` | `str \| None` | auto (camelCase) | `None` |
| `country` | `str \| None` | auto (camelCase) | `None` |
| `path` | `str \| None` | auto (camelCase) | `None` |
| `file_extension` | `str \| None` | `fileExtension` | `None` |

**Właściwości i metody pochodne:**

- `url` — `str | None` (`@computed_field`) — pełny URL plakatu (`size=3`).

## `FilmPhoto`

Zdjęcie / kadr z galerii filmu (`/film/{id}/photos`).

| Pole | Typ | Alias JSON | Domyślnie |
|---|---|---|---|
| `id` | `int` | auto (camelCase) | *wymagane* |
| `source_path` | `str \| None` | `sourcePath` | `None` |
| `file_extension` | `str \| None` | `fileExtension` | `None` |
| `max_dimension_index` | `int \| None` | `maxDimensionIndex` | `None` |
| `film` | `int \| None` | auto (camelCase) | `None` |
| `episode_id` | `int \| None` | `episodeId` | `None` |

**Właściwości i metody pochodne:**

- `photo_url` — `str | None` (`@computed_field`) — pełny URL kadru (`size=2`).

## `FilmCoverPhoto`

Zdjęcie okładkowe w podglądzie filmu.

| Pole | Typ | Alias JSON | Domyślnie |
|---|---|---|---|
| `id` | `int \| None` | auto (camelCase) | `None` |
| `photo` | `FilmPhoto \| None` | auto (camelCase) | `None` |
| `mobile_path` | `str \| None` | `mobilePath` | `None` |
| `vertical_displacement_in_percent` | `int \| None` | `verticalDisplacementInPercent` | `None` |

## `CountryRef`

Kraj produkcji filmu.

| Pole | Typ | Alias JSON | Domyślnie |
|---|---|---|---|
| `id` | `int \| None` | auto (camelCase) | `None` |
| `code` | `str` | auto (camelCase) | *wymagane* |

## `FilmPreview`

Rozszerzony podgląd filmu (`/film/{id}/preview`).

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

## `FilmDescription`

Opis fabuły (`/film/{id}/description`) z helperami czyszczenia znaczników.

| Pole | Typ | Alias JSON | Domyślnie |
|---|---|---|---|
| `id` | `int \| None` | auto (camelCase) | `None` |
| `synopsis` | `str \| None` | auto (camelCase) | `None` |

**Właściwości i metody pochodne:**

- `plain_synopsis` — `str | None` (`@property`) — opis bez znaczników `[typ=id]...[/typ]`.
- `synopsis_entities` — `list[MarkupEntity]` (`@property`) — lista referencji z opisu.
- `parse_synopsis()` — `ParsedText` — zwraca jednocześnie `text` i `entities`.

## `FilmRating`

Ocena społeczności i rozkład głosów 1–10 (`/film/{id}/rating`).

| Pole | Typ | Alias JSON | Domyślnie |
|---|---|---|---|
| `id` | `int \| None` | auto (camelCase) | `None` |
| `count` | `int` | auto (camelCase) | `0` |
| `rate` | `float \| None` | auto (camelCase) | `None` |
| `count_want_to_see` | `int` | `countWantToSee` | `0` |
| `count_vote1` | `int` | `countVote1` | `0` |
| `count_vote2` | `int` | `countVote2` | `0` |
| `count_vote3` | `int` | `countVote3` | `0` |
| `count_vote4` | `int` | `countVote4` | `0` |
| `count_vote5` | `int` | `countVote5` | `0` |
| `count_vote6` | `int` | `countVote6` | `0` |
| `count_vote7` | `int` | `countVote7` | `0` |
| `count_vote8` | `int` | `countVote8` | `0` |
| `count_vote9` | `int` | `countVote9` | `0` |
| `count_vote10` | `int` | `countVote10` | `0` |

**Właściwości i metody pochodne:**

- `vote_distribution` — `dict[int, int]` (`@property`) — mapa `{1: count_vote1, ..., 10: count_vote10}`.

## `CriticsRating`

Zagregowana ocena i liczba ocen krytyków (`/film/{id}/critics/rating`).

| Pole | Typ | Alias JSON | Domyślnie |
|---|---|---|---|
| `count` | `int` | auto (camelCase) | `0` |
| `rate` | `float \| None` | auto (camelCase) | `None` |

## `ReleaseDate`

Pojedyncza data premiery w `FilmDates`.

| Pole | Typ | Alias JSON | Domyślnie |
|---|---|---|---|
| `date_int` | `int \| None` | `dateInt` | `None` |
| `country` | `str \| None` | auto (camelCase) | `None` |
| `description` | `str \| None` | auto (camelCase) | `None` |
| `cinemas_release` | `bool \| None` | `cinemasRelease` | `None` |

**Właściwości i metody pochodne:**

- `as_date` — `datetime.date | None` (`@property`) — sparsowana data z `date_int`.

## `FilmDates`

Daty premier filmu (`/film/{id}/dates`).

| Pole | Typ | Alias JSON | Domyślnie |
|---|---|---|---|
| `world_release_date` | `ReleaseDate \| None` | `worldReleaseDate` | `None` |
| `world_public_release_date` | `ReleaseDate \| None` | `worldPublicReleaseDate` | `None` |
| `polish_release_date` | `ReleaseDate \| None` | `polishReleaseDate` | `None` |
| `polish_public_release_date` | `ReleaseDate \| None` | `polishPublicReleaseDate` | `None` |

## `FilmCounters`

Liczniki nagród, zdjęć, plakatów, wideo i ról (`/film/{id}/counters`).

| Pole | Typ | Alias JSON | Domyślnie |
|---|---|---|---|
| `awards` | `int` | auto (camelCase) | `0` |
| `nominations` | `int` | auto (camelCase) | `0` |
| `photos` | `int` | auto (camelCase) | `0` |
| `relateds` | `int` | auto (camelCase) | `0` |
| `episodes` | `int` | auto (camelCase) | `0` |
| `posters` | `int` | auto (camelCase) | `0` |
| `videos` | `int` | auto (camelCase) | `0` |
| `role_counts` | `dict[str, int]` | `roleCounts` | `dict()` |
| `new` | `bool` | auto (camelCase) | `False` |

## `FilmRole`

Pojedyncza rola osoby w filmie (`/film/{id}/roles/{profession}`).

| Pole | Typ | Alias JSON | Domyślnie |
|---|---|---|---|
| `id` | `int` | auto (camelCase) | *wymagane* |
| `person` | `int` | auto (camelCase) | *wymagane* |
| `profession` | `str \| None` | auto (camelCase) | `None` |
| `film_entity_name` | `str \| None` | `filmEntityName` | `None` |
| `position` | `int \| None` | auto (camelCase) | `None` |
| `attributes` | `int \| None` | auto (camelCase) | `None` |
| `polish_dubbing` | `bool \| None` | `polishDubbing` | `None` |

## `CharacterName`

Nazwa postaci w danej lokalizacji.

| Pole | Typ | Alias JSON | Domyślnie |
|---|---|---|---|
| `name` | `str` | auto (camelCase) | *wymagane* |
| `locale` | `str \| None` | auto (camelCase) | `None` |

## `RoleCharacter`

Postać przypisana do roli aktorskiej.

| Pole | Typ | Alias JSON | Domyślnie |
|---|---|---|---|
| `names` | `list[CharacterName]` | auto (camelCase) | `list()` |

## `ActorCharacters`

Postacie grane przez aktora w ramach jednej roli (`/film/{id}/role/actors/characters`).

| Pole | Typ | Alias JSON | Domyślnie |
|---|---|---|---|
| `role` | `int` | auto (camelCase) | *wymagane* |
| `role_characters` | `list[RoleCharacter]` | `roleCharacters` | `list()` |

**Właściwości i metody pochodne:**

- `character_names` — `list[str]` (`@property`) — spłaszczona lista nazw postaci.

## `TopRole`

Główna, wysoko oceniana rola aktorska (`/film/{id}/top-roles`).

| Pole | Typ | Alias JSON | Domyślnie |
|---|---|---|---|
| `id` | `int` | auto (camelCase) | *wymagane* |
| `person` | `int` | auto (camelCase) | *wymagane* |
| `count` | `int` | auto (camelCase) | `0` |
| `rate` | `float \| None` | auto (camelCase) | `None` |
| `profession` | `str \| None` | auto (camelCase) | `None` |

## `FilmVideo`

Zwiastun lub materiał wideo filmu (`/film/{id}/videos`).

| Pole | Typ | Alias JSON | Domyślnie |
|---|---|---|---|
| `id` | `int` | auto (camelCase) | *wymagane* |
| `name` | `str \| None` | auto (camelCase) | `None` |
| `type` | `str \| None` | auto (camelCase) | `None` |
| `timestamp` | `datetime \| None` | auto (camelCase) | `None` |
| `thumbnail` | `str \| None` | auto (camelCase) | `None` |
| `comments` | `int` | auto (camelCase) | `0` |

## `WebVideoSource`

Bezpośredni plik strumienia wideo (`/webVideo/{videoId}/sources`).

| Pole | Typ | Alias JSON | Domyślnie |
|---|---|---|---|
| `path` | `str` | auto (camelCase) | *wymagane* |
| `mime_type` | `str \| None` | `mimeType` | `None` |
| `height` | `int \| None` | auto (camelCase) | `None` |

**Właściwości i metody pochodne:**

- `stream_url` — `str | None` (`@computed_field`) — pełny URL strumienia CDN.

## `FilmCuriosity`

Ciekawostka o filmie (`/film/{id}/curiosities`).

| Pole | Typ | Alias JSON | Domyślnie |
|---|---|---|---|
| `id` | `int` | auto (camelCase) | *wymagane* |
| `curiosity` | `str \| None` | auto (camelCase) | `None` |
| `category` | `int \| None` | auto (camelCase) | `None` |

**Właściwości i metody pochodne:**

- `plain_curiosity` — `str | None` (`@property`) — ciekawostka bez znaczników.
- `curiosity_entities` — `list[MarkupEntity]` (`@property`) — lista referencji.
- `parse_curiosity()` — `ParsedText` — zwraca `text` i `entities`.

## `EpisodeAirDate`

Data emisji odcinka w sezonie serialu.

| Pole | Typ | Alias JSON | Domyślnie |
|---|---|---|---|
| `episode_id` | `int \| None` | `episodeId` | `None` |
| `air_date_int` | `int \| None` | `airDateInt` | `None` |
| `country` | `str \| None` | auto (camelCase) | `None` |

**Właściwości i metody pochodne:**

- `as_date` — `datetime.date | None` (`@property`) — sparsowana data z `air_date_int`.

## `SerialSeason`

Sezon serialu (`/serial/{serialId}/seasons`).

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

## `Festival`

Festiwal filmowy lub organizacja nagród (`/awards/festivals`).

| Pole | Typ | Alias JSON | Domyślnie |
|---|---|---|---|
| `id` | `int` | auto (camelCase) | *wymagane* |
| `name` | `str \| None` | auto (camelCase) | `None` |
| `full_name` | `str \| None` | `fullName` | `None` |
| `path` | `str \| None` | auto (camelCase) | `None` |

## `BoxOffice`

Budżet produkcji i wpływy kasowe (`/film/{id}/box-office`).

| Pole | Typ | Alias JSON | Domyślnie |
|---|---|---|---|
| `production_budget` | `int \| None` | `productionBudget` | `None` |
| `total_usa_gross` | `int \| None` | `totalUSAGross` | `None` |
| `total_world_gross` | `int \| None` | `totalWorldGross` | `None` |
| `still_grossing` | `bool \| None` | `stillGrossing` | `None` |
| `world_position` | `int \| None` | `worldPosition` | `None` |
| `international_position` | `int \| None` | `internationalPosition` | `None` |
| `budget_position` | `int \| None` | `budgetPosition` | `None` |
| `usa_position` | `int \| None` | `usaposition` | `None` |

## `CinemaPremiereDay`

Dzień premier kinowych z listą ID filmów (`/film/premieres/cinema`).

| Pole | Typ | Alias JSON | Domyślnie |
|---|---|---|---|
| `premiere_date` | `date` | `premiereDate` | *wymagane* |
| `film_ids` | `list[int]` | `filmIds` | `list()` |

## `MostAnticipatedFilm`

Pozycja w rankingu najbardziej oczekiwanych filmów.

| Pole | Typ | Alias JSON | Domyślnie |
|---|---|---|---|
| `id` | `int` | auto (camelCase) | *wymagane* |
| `count_want_to_see` | `int` | `countWantToSee` | `0` |

## `ForumTopic`

Wątek dyskusji z forum filmu sparsowany z HTML.

| Pole | Typ | Alias JSON | Domyślnie |
|---|---|---|---|
| `topic_id` | `int` | `topicId` | *wymagane* |
| `title` | `str` | auto (camelCase) | *wymagane* |
| `url` | `str` | auto (camelCase) | *wymagane* |

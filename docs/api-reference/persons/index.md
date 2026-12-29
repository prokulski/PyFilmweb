[API Reference](../index.md) / **persons**

# `persons — osoby i twórcy`

Metody dostępne pod `client.persons` (`PersonsService` / `AsyncPersonsService`).

> W `AsyncFilmwebClient` każda poniższa metoda ma identyczne parametry i zwracany typ, lecz wymaga `await`.

## Profil i biografia

| Metoda | Opis | Zwraca | Endpoint |
|---|---|---|---|
| [`get_info`](get_info.md) | Podstawowe dane osoby i URL zdjęcia profilowego. | [`PersonInfo`](../models/person.md#personinfo) | `GET /person/{person_id}/info` |
| [`get_preview`](get_preview.md) | Data i miejsce urodzenia, główny zawód i znane filmy. | [`PersonPreview`](../models/person.md#personpreview) | `GET /person/{person_id}/preview` |
| [`get_biographies`](get_biographies.md) | Pełne biografie osoby (z gotowym czyszczeniem znaczników). | `list[`[`PersonBiography`](../models/person.md#personbiography)`]` | `GET /person/{person_id}/biographies` |
| [`get_awards`](get_awards.md) | Lista nagród i nominacji osoby. | `list[`[`PersonAward`](../models/person.md#personaward)`]` | `GET /person/{person_id}/awards` |
| [`get_counters`](get_counters.md) | Liczniki ról, nagród, zdjęć i biografii osoby. | [`PersonCounters`](../models/person.md#personcounters) | `GET /person/{person_id}/counters` |

## Filmografia

| Metoda | Opis | Zwraca | Endpoint |
|---|---|---|---|
| [`get_roles`](get_roles.md) | Filmografia osoby w ramach wskazanej profesji. | `list[`[`PersonRole`](../models/person.md#personrole)`]` | `GET /person/{person_id}/roles/{profession}` |
| [`get_role_ratings`](get_role_ratings.md) | Oceny i liczba głosów filmów z filmografii twórcy. | `list[`[`PersonRoleRating`](../models/person.md#personrolerating)`]` | `GET /person/{person_id}/roles/{profession}/ratings` |

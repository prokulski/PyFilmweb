[API Reference](../index.md) / [persons](index.md) / **get_info**

# `persons.get_info`

Podstawowe dane osoby i URL zdjęcia profilowego.

```python
# sync
client.persons.get_info(person_id: int) -> PersonInfo

# async
await client.persons.get_info(person_id: int) -> PersonInfo
```

**Endpoint:** `GET /person/{person_id}/info`

Szybki endpoint używany m.in. do zamiany `FilmRole.person` na imię i nazwisko.

## Parametry

| Parametr | Typ | Domyślnie | Opis |
|---|---|---|---|
| `person_id` | `int` | *wymagany* | ID osoby w Filmweb (np. `1852763`). |

## Zwracana wartość

Typ: `PersonInfo` — pełna dokumentacja modeli: [`PersonInfo`](../models/person.md#personinfo), [`PersonPoster`](../models/person.md#personposter).

### Pola `PersonInfo`

| Pole | Typ | Alias JSON | Domyślnie |
|---|---|---|---|
| `id` | `int` | auto (camelCase) | *wymagane* |
| `name` | `str \| None` | auto (camelCase) | `None` |
| `poster` | `PersonPoster \| None` | auto (camelCase) | `None` |
| `sex` | `int \| None` | auto (camelCase) | `None` |
| `can_vote` | `bool \| None` | `canVote` | `None` |
| `can_have_forum` | `bool \| None` | `canHaveForum` | `None` |

**Właściwości i metody pochodne:**

- `photo_url` — `str | None` (`@computed_field`) — pełny URL zdjęcia (`size=2`).

## Przykład

```python
with FilmwebClient() as client:
    person = client.persons.get_info(1852763)
    print(person.name, person.photo_url)
```

## Zobacz też

- [`persons.get_preview`](get_preview.md)
- [`films.get_roles`](../films/get_roles.md)

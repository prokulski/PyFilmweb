[API Reference](../index.md) / [persons](index.md) / **get_role_ratings**

# `persons.get_role_ratings`

Oceny i liczba głosów filmów z filmografii twórcy.

```python
# sync
client.persons.get_role_ratings(person_id: int, profession: Profession | str = Profession.DIRECTOR) -> list[PersonRoleRating]

# async
await client.persons.get_role_ratings(person_id: int, profession: Profession | str = Profession.DIRECTOR) -> list[PersonRoleRating]
```

**Endpoint:** `GET /person/{person_id}/roles/{profession}/ratings`

Zwraca listę `PersonRoleRating` — świetny skrót do policzenia średniej lub znalezienia najlepiej ocenianego filmu reżysera/aktora bez N+1 wywołań `films.get_rating`.

## Parametry

| Parametr | Typ | Domyślnie | Opis |
|---|---|---|---|
| `person_id` | `int` | *wymagany* | ID osoby w Filmweb. |
| `profession` | `Profession \| str` | `Profession.DIRECTOR` | Profesja (`Profession` lub string, domyślnie `Profession.DIRECTOR`). |

## Zwracana wartość

Typ: `list[PersonRoleRating]` — pełna dokumentacja modeli: [`PersonRoleRating`](../models/person.md#personrolerating).

### Pola `PersonRoleRating`

| Pole | Typ | Alias JSON | Domyślnie |
|---|---|---|---|
| `id` | `int` | auto (camelCase) | *wymagane* |
| `film` | `int` | auto (camelCase) | *wymagane* |
| `count` | `int` | auto (camelCase) | `0` |
| `rate` | `float \| None` | auto (camelCase) | `None` |
| `entity_name` | `str \| None` | `entityName` | `None` |

## Przykład

```python
from pyfilmweb import FilmwebClient, Profession

with FilmwebClient() as client:
    for rr in client.persons.get_role_ratings(1852763, Profession.DIRECTOR):
        print(f"Film {rr.film}: {rr.rate:.2f}/10 ({rr.count} głosów)")
```

## Zobacz też

- [`persons.get_roles`](get_roles.md)
- [`films.get_rating`](../films/get_rating.md)

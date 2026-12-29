[API Reference](../index.md) / [persons](index.md) / **get_roles**

# `persons.get_roles`

Filmografia osoby w ramach wskazanej profesji.

```python
# sync
client.persons.get_roles(person_id: int, profession: Profession | str = Profession.DIRECTOR) -> list[PersonRole]

# async
await client.persons.get_roles(person_id: int, profession: Profession | str = Profession.DIRECTOR) -> list[PersonRole]
```

**Endpoint:** `GET /person/{person_id}/roles/{profession}`

Zwraca listę `PersonRole` (`film`, `title_year`, `profession`, `film_entity_name`).

## Parametry

| Parametr | Typ | Domyślnie | Opis |
|---|---|---|---|
| `person_id` | `int` | *wymagany* | ID osoby w Filmweb. |
| `profession` | `Profession \| str` | `Profession.DIRECTOR` | Profesja (`Profession` lub string, domyślnie `Profession.DIRECTOR`). |

## Zwracana wartość

Typ: `list[PersonRole]` — pełna dokumentacja modeli: [`PersonRole`](../models/person.md#personrole).

### Pola `PersonRole`

| Pole | Typ | Alias JSON | Domyślnie |
|---|---|---|---|
| `id` | `int` | auto (camelCase) | *wymagane* |
| `film` | `int` | auto (camelCase) | *wymagane* |
| `film_entity_name` | `str \| None` | `filmEntityName` | `None` |
| `title_year` | `int \| None` | `titleYear` | `None` |
| `profession` | `str \| None` | auto (camelCase) | `None` |

## Przykład

```python
from pyfilmweb import FilmwebClient, Profession

with FilmwebClient() as client:
    for r in client.persons.get_roles(1852763, Profession.DIRECTOR)[:5]:
        info = client.films.get_info(r.film)
        print(f"{info.title} ({r.title_year})")
```

## Zobacz też

- [`persons.get_role_ratings`](get_role_ratings.md)
- [`films.get_info`](../films/get_info.md)

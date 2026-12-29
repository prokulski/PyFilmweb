[API Reference](../index.md) / [persons](index.md) / **get_roles**

# `persons.get_roles`

Filmografia osoby w ramach wskazanej profesji.

```python
# sync
client.persons.get_roles(person_id: int, profession: Profession | str = Profession.DIRECTOR) -> list[dict[str, Any]]

# async
await client.persons.get_roles(person_id: int, profession: Profession | str = Profession.DIRECTOR) -> list[dict[str, Any]]
```

**Endpoint:** `GET /person/{person_id}/roles/{profession}`

Zwraca surową listę projektów (każdy zawiera m.in. ID filmu pod kluczem `film` oraz `titleYear`).

## Parametry

| Parametr | Typ | Domyślnie | Opis |
|---|---|---|---|
| `person_id` | `int` | *wymagany* | ID osoby w Filmweb. |
| `profession` | `Profession \| str` | `Profession.DIRECTOR` | Profesja (`Profession` lub string, domyślnie `Profession.DIRECTOR`). |

## Zwracana wartość

Typ: `list[dict[str, Any]]`

## Przykład

```python
from pyfilmweb import FilmwebClient, Profession

with FilmwebClient() as client:
    roles = client.persons.get_roles(1852763, Profession.DIRECTOR)
    for r in roles[:5]:
        info = client.films.get_info(r["film"])
        print(f"{info.title} ({r.get('titleYear')})")
```

## Zobacz też

- [`persons.get_role_ratings`](get_role_ratings.md)
- [`films.get_info`](../films/get_info.md)

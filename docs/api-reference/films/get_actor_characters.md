[API Reference](../index.md) / [films](index.md) / **get_actor_characters**

# `films.get_actor_characters`

Nazwy postaci powiązane z ID ról aktorskich.

```python
# sync
client.films.get_actor_characters(film_id: int) -> list[dict[str, Any]]

# async
await client.films.get_actor_characters(film_id: int) -> list[dict[str, Any]]
```

**Endpoint:** `GET /film/{film_id}/role/actors/characters`

Zwraca listę surowych słowników z kluczem `role` (odpowiada `FilmRole.id`) i zagnieżdżonymi nazwami postaci w `roleCharacters[*].names[*].name`.

## Parametry

| Parametr | Typ | Domyślnie | Opis |
|---|---|---|---|
| `film_id` | `int` | *wymagany* | ID filmu w Filmweb. |

## Zwracana wartość

Typ: `list[dict[str, Any]]`

## Przykład

```python
from pyfilmweb import FilmwebClient, Profession

with FilmwebClient() as client:
    characters = client.films.get_actor_characters(1211)
    char_by_role = {
        c["role"]: " / ".join(
            n["name"] for rc in c.get("roleCharacters", []) for n in rc.get("names", [])
        )
        for c in characters
    }
    for role in client.films.get_roles(1211, Profession.ACTORS)[:5]:
        print(client.persons.get_info(role.person).name, "->", char_by_role.get(role.id, "-"))
```

## Zobacz też

- [`films.get_roles`](get_roles.md)
- [`films.get_top_roles`](get_top_roles.md)

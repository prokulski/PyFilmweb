[API Reference](../index.md) / [films](index.md) / **get_actor_characters**

# `films.get_actor_characters`

Nazwy postaci powiązane z ID ról aktorskich.

```python
# sync
client.films.get_actor_characters(film_id: int) -> list[ActorCharacters]

# async
await client.films.get_actor_characters(film_id: int) -> list[ActorCharacters]
```

**Endpoint:** `GET /film/{film_id}/role/actors/characters`

Zwraca listę `ActorCharacters` z polem `role` (odpowiada `FilmRole.id`) oraz właściwością `character_names`.

## Parametry

| Parametr | Typ | Domyślnie | Opis |
|---|---|---|---|
| `film_id` | `int` | *wymagany* | ID filmu w Filmweb. |

## Zwracana wartość

Typ: `list[ActorCharacters]` — pełna dokumentacja modeli: [`ActorCharacters`](../models/film.md#actorcharacters), [`RoleCharacter`](../models/film.md#rolecharacter), [`CharacterName`](../models/film.md#charactername).

### Pola `ActorCharacters`

| Pole | Typ | Alias JSON | Domyślnie |
|---|---|---|---|
| `role` | `int` | auto (camelCase) | *wymagane* |
| `role_characters` | `list[RoleCharacter]` | `roleCharacters` | `list()` |

**Właściwości i metody pochodne:**

- `character_names` — `list[str]` (`@property`) — spłaszczona lista nazw postaci.

## Przykład

```python
from pyfilmweb import FilmwebClient, Profession

with FilmwebClient() as client:
    char_by_role = {
        c.role: " / ".join(c.character_names)
        for c in client.films.get_actor_characters(1211)
    }
    for role in client.films.get_roles(1211, Profession.ACTORS)[:5]:
        print(client.persons.get_info(role.person).name, "->", char_by_role.get(role.id, "-"))
```

## Zobacz też

- [`films.get_roles`](get_roles.md)
- [`films.get_top_roles`](get_top_roles.md)

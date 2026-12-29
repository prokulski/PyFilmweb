[API Reference](../index.md) / [films](index.md) / **get_roles**

# `films.get_roles`

Twórcy i obsada dla wskazanej profesji (reżyser, scenariusz, zdjęcia, aktorzy, głosy...).

```python
# sync
client.films.get_roles(film_id: int, profession: Profession | str = Profession.DIRECTOR) -> list[FilmRole]

# async
await client.films.get_roles(film_id: int, profession: Profession | str = Profession.DIRECTOR) -> list[FilmRole]
```

**Endpoint:** `GET /film/{film_id}/roles/{profession}`

Dla filmów aktorskich użyj `Profession.ACTORS`; dla animacji (np. Shrek `9509`) obsada głosowa znajduje się pod `Profession.VOICES`. Nazwy osób pobierzesz przez `client.persons.get_info(role.person)`.

## Parametry

| Parametr | Typ | Domyślnie | Opis |
|---|---|---|---|
| `film_id` | `int` | *wymagany* | ID filmu w Filmweb. |
| `profession` | `Profession \| str` | `Profession.DIRECTOR` | Profesja (`Profession` lub string, domyślnie `Profession.DIRECTOR`). |

## Zwracana wartość

Typ: `list[FilmRole]` — pełna dokumentacja modeli: [`FilmRole`](../models/film.md#filmrole).

### Pola `FilmRole`

| Pole | Typ | Alias JSON | Domyślnie |
|---|---|---|---|
| `id` | `int` | auto (camelCase) | *wymagane* |
| `person` | `int` | auto (camelCase) | *wymagane* |
| `profession` | `str \| None` | auto (camelCase) | `None` |
| `film_entity_name` | `str \| None` | `filmEntityName` | `None` |
| `position` | `int \| None` | auto (camelCase) | `None` |
| `attributes` | `int \| None` | auto (camelCase) | `None` |
| `polish_dubbing` | `bool \| None` | `polishDubbing` | `None` |

## Przykład

```python
from pyfilmweb import FilmwebClient, Profession

with FilmwebClient() as client:
    for label, prof in [
        ("Reżyseria", Profession.DIRECTOR),
        ("Scenariusz", Profession.SCREENWRITER),
        ("Zdjęcia", Profession.CINEMATOGRAPHER),
    ]:
        names = [client.persons.get_info(r.person).name for r in client.films.get_roles(1211, prof)]
        print(f"{label}: {', '.join(n for n in names if n)}")
```

## Zobacz też

- [`films.get_actor_characters`](get_actor_characters.md)
- [`films.get_counters`](get_counters.md)
- [`persons.get_info`](../persons/get_info.md)

[API Reference](../index.md) / [films](index.md) / **get_top_roles**

# `films.get_top_roles`

Główne, najlepiej oceniane role aktorskie w filmie.

```python
# sync
client.films.get_top_roles(film_id: int) -> list[dict[str, Any]]

# async
await client.films.get_top_roles(film_id: int) -> list[dict[str, Any]]
```

**Endpoint:** `GET /film/{film_id}/top-roles`

Zwraca surową listę słowników opisujących topowe role powiązane z filmem.

## Parametry

| Parametr | Typ | Domyślnie | Opis |
|---|---|---|---|
| `film_id` | `int` | *wymagany* | ID filmu w Filmweb. |

## Zwracana wartość

Typ: `list[dict[str, Any]]`

## Przykład

```python
with FilmwebClient() as client:
    top_roles = client.films.get_top_roles(1211)
    print(top_roles[:3])
```

## Zobacz też

- [`films.get_roles`](get_roles.md)
- [`films.get_actor_characters`](get_actor_characters.md)

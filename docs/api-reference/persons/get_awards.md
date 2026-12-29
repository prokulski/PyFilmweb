[API Reference](../index.md) / [persons](index.md) / **get_awards**

# `persons.get_awards`

Lista nagród i nominacji osoby.

```python
# sync
client.persons.get_awards(person_id: int) -> list[dict[str, Any]]

# async
await client.persons.get_awards(person_id: int) -> list[dict[str, Any]]
```

**Endpoint:** `GET /person/{person_id}/awards`

Zwraca surową listę słowników opisujących nagrody i nominacje festiwalowe.

## Parametry

| Parametr | Typ | Domyślnie | Opis |
|---|---|---|---|
| `person_id` | `int` | *wymagany* | ID osoby w Filmweb. |

## Zwracana wartość

Typ: `list[dict[str, Any]]`

## Przykład

```python
with FilmwebClient() as client:
    awards = client.persons.get_awards(1852763)
    print("Nagród/nominacji:", len(awards))
```

## Zobacz też

- [`films.get_festivals`](../films/get_festivals.md)

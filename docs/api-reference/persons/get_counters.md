[API Reference](../index.md) / [persons](index.md) / **get_counters**

# `persons.get_counters`

Liczniki ról, nagród, zdjęć i biografii osoby.

```python
# sync
client.persons.get_counters(person_id: int) -> PersonCounters

# async
await client.persons.get_counters(person_id: int) -> PersonCounters
```

**Endpoint:** `GET /person/{person_id}/counters`

Zwraca typowany model `PersonCounters` (`awards`, `nominations`, `role_counts`, `productions_count`, ...).

## Parametry

| Parametr | Typ | Domyślnie | Opis |
|---|---|---|---|
| `person_id` | `int` | *wymagany* | ID osoby w Filmweb. |

## Zwracana wartość

Typ: `PersonCounters` — pełna dokumentacja modeli: [`PersonCounters`](../models/person.md#personcounters).

### Pola `PersonCounters`

| Pole | Typ | Alias JSON | Domyślnie |
|---|---|---|---|
| `descriptions` | `int` | auto (camelCase) | `0` |
| `awards` | `int` | auto (camelCase) | `0` |
| `nominations` | `int` | auto (camelCase) | `0` |
| `photos` | `int` | auto (camelCase) | `0` |
| `curiosities` | `int` | auto (camelCase) | `0` |
| `posters` | `int` | auto (camelCase) | `0` |
| `video` | `int` | auto (camelCase) | `0` |
| `role_counts` | `dict[str, int]` | `roleCounts` | `dict()` |
| `productions_count` | `int` | `productionsCount` | `0` |

## Przykład

```python
with FilmwebClient() as client:
    c = client.persons.get_counters(1852763)
    print(f"Nagrody: {c.awards}, nominacje: {c.nominations}, projekty: {c.productions_count}")
```

## Zobacz też

- [`persons.get_preview`](get_preview.md)

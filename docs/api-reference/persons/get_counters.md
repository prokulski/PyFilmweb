[API Reference](../index.md) / [persons](index.md) / **get_counters**

# `persons.get_counters`

Liczniki ról, nagród, zdjęć i biografii osoby.

```python
# sync
client.persons.get_counters(person_id: int) -> dict[str, Any]

# async
await client.persons.get_counters(person_id: int) -> dict[str, Any]
```

**Endpoint:** `GET /person/{person_id}/counters`

Zwraca surowy słownik z podsumowaniem zasobów przypisanych do osoby.

## Parametry

| Parametr | Typ | Domyślnie | Opis |
|---|---|---|---|
| `person_id` | `int` | *wymagany* | ID osoby w Filmweb. |

## Zwracana wartość

Typ: `dict[str, Any]`

## Przykład

```python
with FilmwebClient() as client:
    print(client.persons.get_counters(1852763))
```

## Zobacz też

- [`persons.get_preview`](get_preview.md)

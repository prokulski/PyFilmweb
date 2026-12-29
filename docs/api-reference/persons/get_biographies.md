[API Reference](../index.md) / [persons](index.md) / **get_biographies**

# `persons.get_biographies`

Pełne biografie osoby (z gotowym czyszczeniem znaczników).

```python
# sync
client.persons.get_biographies(person_id: int) -> list[PersonBiography]

# async
await client.persons.get_biographies(person_id: int) -> list[PersonBiography]
```

**Endpoint:** `GET /person/{person_id}/biographies`

Każdy `PersonBiography` udostępnia surowy `description`, oczyszczony `plain_description` oraz listę referencji `description_entities`.

## Parametry

| Parametr | Typ | Domyślnie | Opis |
|---|---|---|---|
| `person_id` | `int` | *wymagany* | ID osoby w Filmweb. |

## Zwracana wartość

Typ: `list[PersonBiography]` — pełna dokumentacja modeli: [`PersonBiography`](../models/person.md#personbiography), [`ParsedText`](../models/base.md#parsedtext), [`MarkupEntity`](../models/base.md#markupentity).

### Pola `PersonBiography`

| Pole | Typ | Alias JSON | Domyślnie |
|---|---|---|---|
| `id` | `int \| None` | auto (camelCase) | `None` |
| `person` | `int \| None` | auto (camelCase) | `None` |
| `user` | `int \| None` | auto (camelCase) | `None` |
| `description` | `str \| None` | auto (camelCase) | `None` |

**Właściwości i metody pochodne:**

- `plain_description` — `str | None` (`@property`) — biografia bez znaczników.
- `description_entities` — `list[MarkupEntity]` (`@property`) — lista referencji.
- `parse_description()` — `ParsedText` — zwraca `text` i `entities`.

## Przykład

```python
with FilmwebClient() as client:
    for bio in client.persons.get_biographies(1852763):
        print((bio.plain_description or "")[:300])
        print("Encje:", bio.description_entities[:5])
```

## Zobacz też

- [`parse_markup`](../helpers.md#parse_markup)
- [`persons.get_preview`](get_preview.md)

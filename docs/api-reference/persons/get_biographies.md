[API Reference](../index.md) / [persons](index.md) / **get_biographies**

# `persons.get_biographies`

Pełne biografie osoby (z możliwością czyszczenia znaczników).

```python
# sync
client.persons.get_biographies(person_id: int) -> list[dict[str, Any]]

# async
await client.persons.get_biographies(person_id: int) -> list[dict[str, Any]]
```

**Endpoint:** `GET /person/{person_id}/biographies`

Tekst biografii często zawiera znaczniki `[film=...]` i `[person=...]` — użyj `parse_markup`, aby uzyskać czysty tekst i listę referencji.

## Parametry

| Parametr | Typ | Domyślnie | Opis |
|---|---|---|---|
| `person_id` | `int` | *wymagany* | ID osoby w Filmweb. |

## Zwracana wartość

Typ: `list[dict[str, Any]]` — powiązane modele pomocnicze: [`ParsedText`](../models/base.md#parsedtext), [`MarkupEntity`](../models/base.md#markupentity).

## Przykład

```python
from pyfilmweb import FilmwebClient, parse_markup

with FilmwebClient() as client:
    bios = client.persons.get_biographies(1852763)
    if bios:
        parsed = parse_markup(bios[0].get("description"))
        print(parsed.text[:300])
        print("Encje:", parsed.entities[:5])
```

## Zobacz też

- [`parse_markup`](../helpers.md#parse_markup)
- [`persons.get_preview`](get_preview.md)

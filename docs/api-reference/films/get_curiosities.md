[API Reference](../index.md) / [films](index.md) / **get_curiosities**

# `films.get_curiosities`

Ciekawostki z planu i produkcji filmu.

```python
# sync
client.films.get_curiosities(film_id: int) -> list[FilmCuriosity]

# async
await client.films.get_curiosities(film_id: int) -> list[FilmCuriosity]
```

**Endpoint:** `GET /film/{film_id}/curiosities`

Każdy `FilmCuriosity` udostępnia `plain_curiosity` (bez znaczników) oraz `curiosity_entities` (`list[MarkupEntity]`).

## Parametry

| Parametr | Typ | Domyślnie | Opis |
|---|---|---|---|
| `film_id` | `int` | *wymagany* | ID filmu w Filmweb. |

## Zwracana wartość

Typ: `list[FilmCuriosity]` — pełna dokumentacja modeli: [`FilmCuriosity`](../models/film.md#filmcuriosity), [`MarkupEntity`](../models/base.md#markupentity), [`ParsedText`](../models/base.md#parsedtext).

### Pola `FilmCuriosity`

| Pole | Typ | Alias JSON | Domyślnie |
|---|---|---|---|
| `id` | `int` | auto (camelCase) | *wymagane* |
| `curiosity` | `str \| None` | auto (camelCase) | `None` |
| `category` | `int \| None` | auto (camelCase) | `None` |

**Właściwości i metody pochodne:**

- `plain_curiosity` — `str | None` (`@property`) — ciekawostka bez znaczników.
- `curiosity_entities` — `list[MarkupEntity]` (`@property`) — lista referencji.
- `parse_curiosity()` — `ParsedText` — zwraca `text` i `entities`.

## Przykład

```python
with FilmwebClient() as client:
    for cur in client.films.get_curiosities(1211)[:3]:
        print(cur.plain_curiosity)
        print("  Encje:", cur.curiosity_entities)
```

## Zobacz też

- [`films.get_description`](get_description.md)
- [`parse_markup`](../helpers.md#parse_markup)

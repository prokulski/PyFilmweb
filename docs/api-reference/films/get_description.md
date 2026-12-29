[API Reference](../index.md) / [films](index.md) / **get_description**

# `films.get_description`

Główny opis fabuły wraz z czyszczeniem znaczników `[person=...]` / `[film=...]`.

```python
# sync
client.films.get_description(film_id: int) -> FilmDescription | None

# async
await client.films.get_description(film_id: int) -> FilmDescription | None
```

**Endpoint:** `GET /film/{film_id}/description`

Zwraca `None`, gdy film nie ma opisu. Surowy tekst znajdziesz w `synopsis`, tekst bez znaczników w `plain_synopsis`, a listę referencji (typ, ID, etykieta) w `synopsis_entities`.

## Parametry

| Parametr | Typ | Domyślnie | Opis |
|---|---|---|---|
| `film_id` | `int` | *wymagany* | ID filmu w Filmweb. |

## Zwracana wartość

Typ: `FilmDescription | None` — pełna dokumentacja modeli: [`FilmDescription`](../models/film.md#filmdescription), [`ParsedText`](../models/base.md#parsedtext), [`MarkupEntity`](../models/base.md#markupentity).

### Pola `FilmDescription`

| Pole | Typ | Alias JSON | Domyślnie |
|---|---|---|---|
| `id` | `int \| None` | auto (camelCase) | `None` |
| `synopsis` | `str \| None` | auto (camelCase) | `None` |

**Właściwości i metody pochodne:**

- `plain_synopsis` — `str | None` (`@property`) — opis bez znaczników `[typ=id]...[/typ]`.
- `synopsis_entities` — `list[MarkupEntity]` (`@property`) — lista referencji z opisu.
- `parse_synopsis()` — `ParsedText` — zwraca jednocześnie `text` i `entities`.

## Przykład

```python
with FilmwebClient() as client:
    desc = client.films.get_description(1211)
    if desc:
        print(desc.plain_synopsis)
        for ent in desc.synopsis_entities:
            print(f"  {ent.kind}:{ent.id} -> {ent.label}")
```

## Zobacz też

- [`films.get_info`](get_info.md)
- [`parse_markup`](../helpers.md#parse_markup)

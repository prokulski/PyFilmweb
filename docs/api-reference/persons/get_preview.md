[API Reference](../index.md) / [persons](index.md) / **get_preview**

# `persons.get_preview`

Data i miejsce urodzenia, główny zawód i znane filmy.

```python
# sync
client.persons.get_preview(person_id: int) -> PersonPreview

# async
await client.persons.get_preview(person_id: int) -> PersonPreview
```

**Endpoint:** `GET /person/{person_id}/preview`

Data urodzenia i śmierci są dostępne jako `datetime.date` przez `info.birth_date` oraz `info.death_date`.

## Parametry

| Parametr | Typ | Domyślnie | Opis |
|---|---|---|---|
| `person_id` | `int` | *wymagany* | ID osoby w Filmweb. |

## Zwracana wartość

Typ: `PersonPreview` — pełna dokumentacja modeli: [`PersonPreview`](../models/person.md#personpreview), [`PersonPreviewInfo`](../models/person.md#personpreviewinfo), [`Birthplace`](../models/person.md#birthplace), [`PersonPoster`](../models/person.md#personposter).

### Pola `PersonPreview`

| Pole | Typ | Alias JSON | Domyślnie |
|---|---|---|---|
| `id` | `int` | auto (camelCase) | *wymagane* |
| `name` | `str \| None` | auto (camelCase) | `None` |
| `sex` | `int \| None` | auto (camelCase) | `None` |
| `info` | `PersonPreviewInfo \| None` | auto (camelCase) | `None` |
| `birthplace` | `Birthplace \| None` | auto (camelCase) | `None` |
| `films_known_for` | `list[int]` | `filmsKnownFor` | `list()` |
| `main_profession` | `str \| None` | `mainProfession` | `None` |
| `poster` | `PersonPoster \| None` | auto (camelCase) | `None` |

**Właściwości i metody pochodne:**

- `photo_url` — `str | None` (`@computed_field`) — pełny URL zdjęcia (`size=2`).

## Przykład

```python
with FilmwebClient() as client:
    prev = client.persons.get_preview(1852763)
    birth = prev.info.birth_date if prev.info else None
    city = prev.birthplace.city_name if prev.birthplace else None
    print(f"{prev.name} — ur. {birth} w {city}, zawód: {prev.main_profession}")
```

## Zobacz też

- [`persons.get_info`](get_info.md)
- [`persons.get_biographies`](get_biographies.md)

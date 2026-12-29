[API Reference](../index.md) / [films](index.md) / **get_preview**

# `films.get_preview`

Kraj produkcji, gatunki, czas trwania i skrótowy podgląd filmu.

```python
# sync
client.films.get_preview(film_id: int) -> dict[str, Any]

# async
await client.films.get_preview(film_id: int) -> dict[str, Any]
```

**Endpoint:** `GET /film/{film_id}/preview`

Zwraca surowy słownik z podglądem filmu (`countries`, `genres`, `duration`, `mainCast`, `directors`, `plot`). Przy pustej odpowiedzi zwraca `{}`.

## Parametry

| Parametr | Typ | Domyślnie | Opis |
|---|---|---|---|
| `film_id` | `int` | *wymagany* | ID filmu w Filmweb. |

## Zwracana wartość

Typ: `dict[str, Any]`

## Przykład

```python
with FilmwebClient() as client:
    prev = client.films.get_preview(1211)
    countries = [c["code"] for c in prev.get("countries", [])]
    genres = [g["name"]["text"] for g in prev.get("genres", [])]
    print(f"Kraj: {', '.join(countries)} | Gatunki: {', '.join(genres)} | {prev.get('duration')} min")
```

## Zobacz też

- [`films.get_info`](get_info.md)
- [`films.get_description`](get_description.md)
- [`films.get_genres`](get_genres.md)

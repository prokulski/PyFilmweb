[API Reference](../index.md) / [films](index.md) / **get_curiosities**

# `films.get_curiosities`

Ciekawostki z planu i produkcji filmu.

```python
# sync
client.films.get_curiosities(film_id: int) -> list[dict[str, Any]]

# async
await client.films.get_curiosities(film_id: int) -> list[dict[str, Any]]
```

**Endpoint:** `GET /film/{film_id}/curiosities`

Zwraca listę surowych słowników z ciekawostkami powiązanymi z filmem.

## Parametry

| Parametr | Typ | Domyślnie | Opis |
|---|---|---|---|
| `film_id` | `int` | *wymagany* | ID filmu w Filmweb. |

## Zwracana wartość

Typ: `list[dict[str, Any]]`

## Przykład

```python
with FilmwebClient() as client:
    trivia = client.films.get_curiosities(1211)
    print("Ciekawostek:", len(trivia))
```

## Zobacz też

- [`films.get_description`](get_description.md)

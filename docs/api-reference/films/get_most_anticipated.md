[API Reference](../index.md) / [films](index.md) / **get_most_anticipated**

# `films.get_most_anticipated`

Ranking filmów z największą liczbą głosów „chcę zobaczyć”.

```python
# sync
client.films.get_most_anticipated() -> list[MostAnticipatedFilm]

# async
await client.films.get_most_anticipated() -> list[MostAnticipatedFilm]
```

**Endpoint:** `GET /ratings/film/most-want-to-see`

Zwraca listę `MostAnticipatedFilm` (`id`, `count_want_to_see`).

## Zwracana wartość

Typ: `list[MostAnticipatedFilm]` — pełna dokumentacja modeli: [`MostAnticipatedFilm`](../models/film.md#mostanticipatedfilm).

### Pola `MostAnticipatedFilm`

| Pole | Typ | Alias JSON | Domyślnie |
|---|---|---|---|
| `id` | `int` | auto (camelCase) | *wymagane* |
| `count_want_to_see` | `int` | `countWantToSee` | `0` |

## Przykład

```python
with FilmwebClient() as client:
    for item in client.films.get_most_anticipated()[:5]:
        info = client.films.get_info(item.id)
        print(f"{info.title} ({info.year}) — {item.count_want_to_see} WTS")
```

## Zobacz też

- [`films.get_rating`](get_rating.md)
- [`vod.get_top`](../vod/get_top.md)

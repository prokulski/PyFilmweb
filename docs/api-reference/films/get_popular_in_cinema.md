[API Reference](../index.md) / [films](index.md) / **get_popular_in_cinema**

# `films.get_popular_in_cinema`

ID filmów aktualnie najpopularniejszych w kinach.

```python
# sync
client.films.get_popular_in_cinema() -> list[int]

# async
await client.films.get_popular_in_cinema() -> list[int]
```

**Endpoint:** `GET /film/popular/in-cinema`

Zwraca posortowaną listę ID filmów — metadane każdego pobierzesz przez `get_info(film_id)`.

## Zwracana wartość

Typ: `list[int]`

## Przykład

```python
with FilmwebClient() as client:
    pop_ids = client.films.get_popular_in_cinema()
    if pop_ids:
        top = client.films.get_info(pop_ids[0])
        print(f"#1 w kinach: {top.title} ({top.year})")
```

## Zobacz też

- [`films.get_cinema_premieres`](get_cinema_premieres.md)
- [`films.get_info`](get_info.md)

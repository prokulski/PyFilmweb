[API Reference](../index.md) / [films](index.md) / **get_cinema_premieres**

# `films.get_cinema_premieres`

Kalendarz premier kinowych (`YYYY-MM-DD -> [film_id, ...]`).

```python
# sync
client.films.get_cinema_premieres() -> dict[str, list[int]]

# async
await client.films.get_cinema_premieres() -> dict[str, list[int]]
```

**Endpoint:** `GET /film/premieres/cinema`

Zwraca mapowanie dat ISO na listy ID filmów wchodzących do kin danego dnia.

## Zwracana wartość

Typ: `dict[str, list[int]]`

## Przykład

```python
with FilmwebClient() as client:
    premieres = client.films.get_cinema_premieres()
    for day, film_ids in list(premieres.items())[:3]:
        print(day, film_ids)
```

## Zobacz też

- [`films.get_popular_in_cinema`](get_popular_in_cinema.md)
- [`films.get_dates`](get_dates.md)

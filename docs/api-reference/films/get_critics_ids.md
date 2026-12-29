[API Reference](../index.md) / [films](index.md) / **get_critics_ids**

# `films.get_critics_ids`

Lista ID użytkowników-krytyków powiązanych z filmem.

```python
# sync
client.films.get_critics_ids(film_id: int) -> list[int]

# async
await client.films.get_critics_ids(film_id: int) -> list[int]
```

**Endpoint:** `GET /film/{film_id}/critics`

Zwraca listę identyfikatorów użytkowników Filmweb oznaczonych jako krytycy dla danego tytułu (bez ich indywidualnych ocen).

## Parametry

| Parametr | Typ | Domyślnie | Opis |
|---|---|---|---|
| `film_id` | `int` | *wymagany* | ID filmu w Filmweb. |

## Zwracana wartość

Typ: `list[int]`

## Przykład

```python
with FilmwebClient() as client:
    critic_ids = client.films.get_critics_ids(9509)
    print(f"Liczba ID krytyków: {len(critic_ids)}, przykładowe: {critic_ids[:5]}")
```

## Zobacz też

- [`films.get_critics_rating`](get_critics_rating.md)

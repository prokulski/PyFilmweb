[API Reference](../index.md) / [films](index.md) / **get_festivals**

# `films.get_festivals`

Lista festiwali filmowych i organizacji przyznających nagrody.

```python
# sync
client.films.get_festivals() -> list[dict[str, Any]]

# async
await client.films.get_festivals() -> list[dict[str, Any]]
```

**Endpoint:** `GET /awards/festivals`

Słownikowy endpoint użyteczny przy mapowaniu ID nagród i festiwali.

## Zwracana wartość

Typ: `list[dict[str, Any]]`

## Przykład

```python
with FilmwebClient() as client:
    festivals = client.films.get_festivals()
    print("Festiwali:", len(festivals))
```

## Zobacz też

- [`persons.get_awards`](../persons/get_awards.md)

[API Reference](../index.md) / [tv](index.md) / **get_channels**

# `tv.get_channels`

Lista wszystkich kanałów telewizyjnych w bazie Filmweb.

```python
# sync
client.tv.get_channels() -> list[TvChannel]

# async
await client.tv.get_channels() -> list[TvChannel]
```

**Endpoint:** `GET /channels`

Zwraca listę `TvChannel` z `id` potrzebnym do wywołania `get_guide(channel_id)`.

## Zwracana wartość

Typ: `list[TvChannel]` — pełna dokumentacja modeli: [`TvChannel`](../models/tv.md#tvchannel).

### Pola `TvChannel`

| Pole | Typ | Alias JSON | Domyślnie |
|---|---|---|---|
| `id` | `int` | auto (camelCase) | *wymagane* |
| `name` | `str` | auto (camelCase) | *wymagane* |
| `alternative_name` | `str \| None` | `alternativeName` | `None` |
| `logo` | `str \| None` | auto (camelCase) | `None` |
| `start_day_hour` | `int \| None` | `startDayHour` | `None` |

## Przykład

```python
with FilmwebClient() as client:
    channels = client.tv.get_channels()
    print(f"Kanałów: {len(channels)}, pierwszy: {channels[0].name} (ID: {channels[0].id})")
```

## Zobacz też

- [`tv.get_popular_channels`](get_popular_channels.md)
- [`tv.get_guide`](get_guide.md)

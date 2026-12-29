[API Reference](../index.md) / [tv](index.md) / **get_popular_channels**

# `tv.get_popular_channels`

Lista najpopularniejszych kanałów telewizyjnych.

```python
# sync
client.tv.get_popular_channels() -> list[TvChannel]

# async
await client.tv.get_popular_channels() -> list[TvChannel]
```

**Endpoint:** `GET /popular-channels`

Skrócona lista głównych stacji TV zwracana jako `list[TvChannel]`.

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
    print([c.name for c in client.tv.get_popular_channels()[:10]])
```

## Zobacz też

- [`tv.get_channels`](get_channels.md)
- [`tv.get_guide`](get_guide.md)

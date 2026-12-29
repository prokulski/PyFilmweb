[API Reference](../index.md) / [tv](index.md) / **get_guide**

# `tv.get_guide`

Pełny program telewizyjny stacji na wybrany dzień.

```python
# sync
client.tv.get_guide(channel_id: int, on_date: date | str | None = None) -> list[TvProgram]

# async
await client.tv.get_guide(channel_id: int, on_date: date | str | None = None) -> list[TvProgram]
```

**Endpoint:** `GET /channels/{channel_id}/tv-guide?date=YYYY-MM-DD`

Każda pozycja (`TvProgram`) zawiera `title`, `zoned_start_time` (timezone-aware `datetime`), `duration`, opis oraz opcjonalnie ID filmu/serialu i ocenę.

## Parametry

| Parametr | Typ | Domyślnie | Opis |
|---|---|---|---|
| `channel_id` | `int` | *wymagany* | ID kanału TV (z `get_channels`). |
| `on_date` | `date \| str \| None` | `None` | Data (`date | str | None`, domyślnie dziś). |

## Zwracana wartość

Typ: `list[TvProgram]` — pełna dokumentacja modeli: [`TvProgram`](../models/tv.md#tvprogram).

### Pola `TvProgram`

| Pole | Typ | Alias JSON | Domyślnie |
|---|---|---|---|
| `channel` | `int \| None` | auto (camelCase) | `None` |
| `title` | `str` | auto (camelCase) | *wymagane* |
| `description` | `str \| None` | auto (camelCase) | `None` |
| `notes` | `str \| None` | auto (camelCase) | `None` |
| `duration` | `int \| None` | auto (camelCase) | `None` |
| `zoned_start_time` | `datetime \| None` | `zonedStartTime` | `None` |
| `type` | `int \| None` | auto (camelCase) | `None` |
| `film` | `int \| None` | auto (camelCase) | `None` |
| `serial` | `int \| None` | auto (camelCase) | `None` |
| `rate` | `float \| None` | auto (camelCase) | `None` |

## Przykład

```python
from datetime import date
from pyfilmweb import FilmwebClient

with FilmwebClient() as client:
    ch = client.tv.get_channels()[0]
    for prog in client.tv.get_guide(ch.id, on_date=date.today())[:5]:
        t = prog.zoned_start_time.strftime("%H:%M") if prog.zoned_start_time else "--:--"
        print(f"[{t}] {prog.title} ({prog.duration} min)")
```

## Zobacz też

- [`tv.get_channels`](get_channels.md)

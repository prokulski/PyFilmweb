[API Reference](../index.md) / [vod](index.md) / **get_original_releases**

# `vod.get_original_releases`

Kalendarz premier własnych platform VOD (np. Netflix Originals).

```python
# sync
client.vod.get_original_releases(item_type: VodItemType | str = VodItemType.FILM, date_from: date | str | None = None, date_until: date | str | None = None, country: str = 'PL') -> list[VodOriginalRelease]

# async
await client.vod.get_original_releases(item_type: VodItemType | str = VodItemType.FILM, date_from: date | str | None = None, date_until: date | str | None = None, country: str = 'PL') -> list[VodOriginalRelease]
```

**Endpoint:** `GET /vod/originals/releases?type=...&country=...&from=...&until=...`

Parametr `item_type` przyjmuje `VodItemType.FILM` lub `VodItemType.SERIAL` (lub string).

## Parametry

| Parametr | Typ | Domyślnie | Opis |
|---|---|---|---|
| `item_type` | `VodItemType \| str` | `VodItemType.FILM` | Typ tytułu (`VodItemType | str`, domyślnie `VodItemType.FILM`). |
| `date_from` | `date \| str \| None` | `None` | Początek zakresu (`date | str | None`, domyślnie dziś). |
| `date_until` | `date \| str \| None` | `None` | Koniec zakresu (`date | str | None`, domyślnie dziś). |
| `country` | `str` | `'PL'` | Kod kraju (domyślnie `"PL"`). |

## Zwracana wartość

Typ: `list[VodOriginalRelease]` — pełna dokumentacja modeli: [`VodOriginalRelease`](../models/vod.md#vodoriginalrelease).

### Pola `VodOriginalRelease`

| Pole | Typ | Alias JSON | Domyślnie |
|---|---|---|---|
| `film` | `int` | auto (camelCase) | *wymagane* |
| `incomplete_date` | `int \| None` | `incompleteDate` | `None` |
| `country` | `str \| None` | auto (camelCase) | `None` |
| `count_want_to_see` | `int` | `countWantToSee` | `0` |

## Przykład

```python
from datetime import date, timedelta
from pyfilmweb import FilmwebClient, VodItemType

today = date.today()
with FilmwebClient() as client:
    releases = client.vod.get_original_releases(
        VodItemType.FILM,
        date_from=today - timedelta(days=30),
        date_until=today,
    )
    print("Premier oryginalnych:", len(releases))
```

## Zobacz też

- [`vod.get_top`](get_top.md)

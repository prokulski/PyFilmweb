[API Reference](../index.md) / [vod](index.md) / **get_top**

# `vod.get_top`

Najpopularniejsze i najbardziej oczekiwane tytuły VOD w oknie dat.

```python
# sync
client.vod.get_top(date_from: date | str, date_until: date | str, country_code: str = 'PL') -> list[VodTopItem]

# async
await client.vod.get_top(date_from: date | str, date_until: date | str, country_code: str = 'PL') -> list[VodTopItem]
```

**Endpoint:** `GET /vod/top?from=YYYY-MM-DD&until=YYYY-MM-DD&countryCode=PL`

Akceptuje zarówno `datetime.date`, jak i stringi `YYYY-MM-DD`.

## Parametry

| Parametr | Typ | Domyślnie | Opis |
|---|---|---|---|
| `date_from` | `date \| str` | *wymagany* | Początek zakresu (`date | str`). |
| `date_until` | `date \| str` | *wymagany* | Koniec zakresu (`date | str`). |
| `country_code` | `str` | `'PL'` | Kod kraju (domyślnie `"PL"`). |

## Zwracana wartość

Typ: `list[VodTopItem]` — pełna dokumentacja modeli: [`VodTopItem`](../models/vod.md#vodtopitem).

### Pola `VodTopItem`

| Pole | Typ | Alias JSON | Domyślnie |
|---|---|---|---|
| `film` | `int` | auto (camelCase) | *wymagane* |
| `start` | `datetime \| None` | auto (camelCase) | `None` |
| `incomplete_date` | `int \| None` | `incompleteDate` | `None` |
| `count_want_to_see` | `int` | `countWantToSee` | `0` |

## Przykład

```python
from datetime import date, timedelta
from pyfilmweb import FilmwebClient

today = date.today()
with FilmwebClient() as client:
    for item in client.vod.get_top(today - timedelta(days=30), today)[:5]:
        print(item.film, item.start, item.count_want_to_see)
```

## Zobacz też

- [`vod.get_original_releases`](get_original_releases.md)
- [`films.get_most_anticipated`](../films/get_most_anticipated.md)

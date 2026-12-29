[API Reference](../index.md) / [vod](index.md) / **get_providers**

# `vod.get_providers`

Lista wszystkich obsługiwanych platform VOD w kraju.

```python
# sync
client.vod.get_providers(country_code: str = 'PL') -> list[VodProvider]

# async
await client.vod.get_providers(country_code: str = 'PL') -> list[VodProvider]
```

**Endpoint:** `GET /vod/providers/list?countryCode=PL`

Zwraca listę `VodProvider` (np. Netflix, HBO Max, Disney+, Player). Zbuduj z niej mapę `{id: display_name}`, aby opisać wyniki `get_film_offers`.

## Parametry

| Parametr | Typ | Domyślnie | Opis |
|---|---|---|---|
| `country_code` | `str` | `'PL'` | Kod kraju ISO-2 (domyślnie `"PL"`). |

## Zwracana wartość

Typ: `list[VodProvider]` — pełna dokumentacja modeli: [`VodProvider`](../models/vod.md#vodprovider).

### Pola `VodProvider`

| Pole | Typ | Alias JSON | Domyślnie |
|---|---|---|---|
| `id` | `int` | auto (camelCase) | *wymagane* |
| `name` | `str` | auto (camelCase) | *wymagane* |
| `display_name` | `str` | `displayName` | *wymagane* |
| `path` | `str \| None` | auto (camelCase) | `None` |
| `order` | `int \| None` | auto (camelCase) | `None` |
| `promoted` | `bool` | auto (camelCase) | `False` |
| `link` | `str \| None` | auto (camelCase) | `None` |
| `abonaments` | `str \| None` | auto (camelCase) | `None` |
| `has_films` | `bool` | `hasFilms` | `False` |
| `has_serials` | `bool` | `hasSerials` | `False` |
| `has_tvshows` | `bool` | `hasTvshows` | `False` |
| `original_producer` | `bool` | `originalProducer` | `False` |
| `distributor` | `int \| None` | auto (camelCase) | `None` |
| `country_code` | `str \| None` | `countryCode` | `None` |
| `ranking_name` | `str \| None` | `rankingName` | `None` |

## Przykład

```python
with FilmwebClient() as client:
    providers = client.vod.get_providers("PL")
    print([p.display_name for p in providers if p.promoted][:6])
```

## Zobacz też

- [`vod.get_film_offers`](get_film_offers.md)

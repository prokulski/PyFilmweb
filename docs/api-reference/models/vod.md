[API Reference](../index.md) / [models](index.md) / **vod**

# VOD

Modele odpowiedzi dla `client.vod`.

## Modele w tym module

| Model | Opis |
|---|---|
| [`VodProvider`](#vodprovider) | Platforma VOD (`/vod/providers/list`). |
| [`VodPayment`](#vodpayment) | Opcja cenowa oferty VOD (cena w groszach). |
| [`VodOffer`](#vodoffer) | Dostępność filmu na platformie VOD (`/vod/film/{filmId}/providers/list`). |
| [`VodTopItem`](#vodtopitem) | Pozycja w rankingu `/vod/top`. |
| [`VodOriginalRelease`](#vodoriginalrelease) | Premiera oryginalna platformy VOD (`/vod/originals/releases`). |

## `VodProvider`

Platforma VOD (`/vod/providers/list`).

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

## `VodPayment`

Opcja cenowa oferty VOD (cena w groszach).

| Pole | Typ | Alias JSON | Domyślnie |
|---|---|---|---|
| `film_vod` | `int \| None` | `filmVod` | `None` |
| `access_type` | `int \| None` | `accessType` | `None` |
| `currency` | `int \| None` | auto (camelCase) | `None` |
| `price` | `int \| None` | auto (camelCase) | `None` |
| `buy` | `bool` | auto (camelCase) | `False` |
| `rent` | `bool` | auto (camelCase) | `False` |
| `free` | `bool` | auto (camelCase) | `False` |
| `subscription` | `bool` | auto (camelCase) | `False` |
| `internet_tv` | `bool` | `internetTv` | `False` |

**Właściwości i metody pochodne:**

- `price_pln` — `float | None` (`@property`) — cena w złotych (`price / 100`).

## `VodOffer`

Dostępność filmu na platformie VOD (`/vod/film/{filmId}/providers/list`).

| Pole | Typ | Alias JSON | Domyślnie |
|---|---|---|---|
| `id` | `int` | auto (camelCase) | *wymagane* |
| `vod_provider` | `int` | `vodProvider` | *wymagane* |
| `film` | `int \| None` | auto (camelCase) | `None` |
| `start` | `datetime \| None` | auto (camelCase) | `None` |
| `end` | `datetime \| None` | auto (camelCase) | `None` |
| `link` | `str \| None` | auto (camelCase) | `None` |
| `external_id` | `str \| None` | `externalId` | `None` |
| `status` | `int \| None` | auto (camelCase) | `None` |
| `payments` | `list[VodPayment]` | auto (camelCase) | `list()` |
| `start_set_manually` | `bool` | `startSetManually` | `False` |

## `VodTopItem`

Pozycja w rankingu `/vod/top`.

| Pole | Typ | Alias JSON | Domyślnie |
|---|---|---|---|
| `film` | `int` | auto (camelCase) | *wymagane* |
| `start` | `datetime \| None` | auto (camelCase) | `None` |
| `incomplete_date` | `int \| None` | `incompleteDate` | `None` |
| `count_want_to_see` | `int` | `countWantToSee` | `0` |

## `VodOriginalRelease`

Premiera oryginalna platformy VOD (`/vod/originals/releases`).

| Pole | Typ | Alias JSON | Domyślnie |
|---|---|---|---|
| `film` | `int` | auto (camelCase) | *wymagane* |
| `incomplete_date` | `int \| None` | `incompleteDate` | `None` |
| `country` | `str \| None` | auto (camelCase) | `None` |
| `count_want_to_see` | `int` | `countWantToSee` | `0` |

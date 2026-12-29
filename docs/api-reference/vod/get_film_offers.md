[API Reference](../index.md) / [vod](index.md) / **get_film_offers**

# `vod.get_film_offers`

Gdzie obejrzeć film (platformy, linki, ceny wypożyczenia/zakupu).

```python
# sync
client.vod.get_film_offers(film_id: int) -> list[VodOffer]

# async
await client.vod.get_film_offers(film_id: int) -> list[VodOffer]
```

**Endpoint:** `GET /vod/film/{film_id}/providers/list`

Każda oferta ma listę `payments` (`VodPayment`), w której `price` jest w groszach, a właściwość `price_pln` zwraca kwotę w złotych.

## Parametry

| Parametr | Typ | Domyślnie | Opis |
|---|---|---|---|
| `film_id` | `int` | *wymagany* | ID filmu w Filmweb. |

## Zwracana wartość

Typ: `list[VodOffer]` — pełna dokumentacja modeli: [`VodOffer`](../models/vod.md#vodoffer), [`VodPayment`](../models/vod.md#vodpayment).

### Pola `VodOffer`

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

## Przykład

```python
with FilmwebClient() as client:
    names = {p.id: p.display_name for p in client.vod.get_providers("PL")}
    for offer in client.vod.get_film_offers(9509)[:5]:
        prices = [f"{pm.price_pln:.2f} zł" for pm in offer.payments if pm.price_pln is not None]
        print(names.get(offer.vod_provider), offer.link, prices)
```

## Zobacz też

- [`vod.get_providers`](get_providers.md)

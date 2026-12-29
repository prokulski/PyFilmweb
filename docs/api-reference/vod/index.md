[API Reference](../index.md) / **vod**

# `vod — platformy i oferty VOD`

Metody dostępne pod `client.vod` (`VodService` / `AsyncVodService`).

> W `AsyncFilmwebClient` każda poniższa metoda ma identyczne parametry i zwracany typ, lecz wymaga `await`.

## Platformy i dostępność

| Metoda | Opis | Zwraca | Endpoint |
|---|---|---|---|
| [`get_providers`](get_providers.md) | Lista wszystkich obsługiwanych platform VOD w kraju. | `list[`[`VodProvider`](../models/vod.md#vodprovider)`]` | `GET /vod/providers/list?countryCode=PL` |
| [`get_film_offers`](get_film_offers.md) | Gdzie obejrzeć film (platformy, linki, ceny wypożyczenia/zakupu). | `list[`[`VodOffer`](../models/vod.md#vodoffer)`]` | `GET /vod/film/{film_id}/providers/list` |

## Rankingi i premiery

| Metoda | Opis | Zwraca | Endpoint |
|---|---|---|---|
| [`get_top`](get_top.md) | Najpopularniejsze i najbardziej oczekiwane tytuły VOD w oknie dat. | `list[`[`VodTopItem`](../models/vod.md#vodtopitem)`]` | `GET /vod/top?from=YYYY-MM-DD&until=YYYY-MM-DD&countryCode=PL` |
| [`get_original_releases`](get_original_releases.md) | Kalendarz premier własnych platform VOD (np. Netflix Originals). | `list[`[`VodOriginalRelease`](../models/vod.md#vodoriginalrelease)`]` | `GET /vod/originals/releases?type=...&country=...&from=...&until=...` |

[API Reference](../index.md) / **tv**

# `tv — kanały i program telewizyjny`

Metody dostępne pod `client.tv` (`TvService` / `AsyncTvService`).

> W `AsyncFilmwebClient` każda poniższa metoda ma identyczne parametry i zwracany typ, lecz wymaga `await`.

## Kanały i ramówka

| Metoda | Opis | Zwraca | Endpoint |
|---|---|---|---|
| [`get_channels`](get_channels.md) | Lista wszystkich kanałów telewizyjnych w bazie Filmweb. | `list[`[`TvChannel`](../models/tv.md#tvchannel)`]` | `GET /channels` |
| [`get_popular_channels`](get_popular_channels.md) | Lista najpopularniejszych kanałów telewizyjnych. | `list[`[`TvChannel`](../models/tv.md#tvchannel)`]` | `GET /popular-channels` |
| [`get_guide`](get_guide.md) | Pełny program telewizyjny stacji na wybrany dzień. | `list[`[`TvProgram`](../models/tv.md#tvprogram)`]` | `GET /channels/{channel_id}/tv-guide?date=YYYY-MM-DD` |

[API Reference](../index.md) / **search**

# `search — wyszukiwarka`

Metody dostępne pod `client.search` (`SearchService` / `AsyncSearchService`).

> W `AsyncFilmwebClient` każda poniższa metoda ma identyczne parametry i zwracany typ, lecz wymaga `await`.

## Wyszukiwanie globalne i per kategoria

| Metoda | Opis | Zwraca | Endpoint |
|---|---|---|---|
| [`all`](all.md) | Globalne wyszukiwanie we wszystkich kategoriach z licznikami. | [`SearchResponse`](../models/search.md#searchresponse) | `GET /search?query=...&page=...` |
| [`live`](live.md) | Szybkie wyszukiwanie / autocomplete z główną obsadą. | `dict[str, Any]` | `GET /live/search?query=...` |
| [`films`](films.md) | Wyszukiwanie wyłącznie filmów. | `dict[str, Any]` | `GET /films/search?query=...&page=...` |
| [`serials`](serials.md) | Wyszukiwanie wyłącznie seriali. | `dict[str, Any]` | `GET /serials/search?query=...&page=...` |
| [`persons`](persons.md) | Wyszukiwanie wyłącznie osób (aktorzy, reżyserzy, ekipa). | `dict[str, Any]` | `GET /persons/search?query=...&page=...` |

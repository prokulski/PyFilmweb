[API Reference](../index.md) / **search**

# `search — wyszukiwarka`

Metody dostępne pod `client.search` (`SearchService` / `AsyncSearchService`).

> W `AsyncFilmwebClient` każda poniższa metoda ma identyczne parametry i zwracany typ, lecz wymaga `await`.

## Wyszukiwanie globalne i per kategoria

| Metoda | Opis | Zwraca | Endpoint |
|---|---|---|---|
| [`all`](all.md) | Globalne wyszukiwanie we wszystkich kategoriach z licznikami. | [`SearchResponse`](../models/search.md#searchresponse) | `GET /search?query=...&page=...` |
| [`live`](live.md) | Szybkie wyszukiwanie / autocomplete z główną obsadą. | [`SearchCategoryResponse`](../models/search.md#searchcategoryresponse) | `GET /live/search?query=...` |
| [`films`](films.md) | Wyszukiwanie wyłącznie filmów. | [`SearchCategoryResponse`](../models/search.md#searchcategoryresponse) | `GET /films/search?query=...&page=...` |
| [`serials`](serials.md) | Wyszukiwanie wyłącznie seriali. | [`SearchCategoryResponse`](../models/search.md#searchcategoryresponse) | `GET /serials/search?query=...&page=...` |
| [`persons`](persons.md) | Wyszukiwanie wyłącznie osób (aktorzy, reżyserzy, ekipa). | [`SearchCategoryResponse`](../models/search.md#searchcategoryresponse) | `GET /persons/search?query=...&page=...` |

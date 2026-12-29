[API Reference](index.md) / **client**

# Klienci, konfiguracja, enumy i wyjątki

## `FilmwebClient`

`FilmwebClient(config: ClientConfig | None = None, *, http_client: httpx.Client | None = None)`

Synchroniczny klient z keep-alive (`httpx.Client`). Zamykaj go przez `with` lub `close()`.

Atrybuty serwisów: [`films`](films/index.md), [`persons`](persons/index.md), [`cinema`](cinema/index.md), [`vod`](vod/index.md), [`tv`](tv/index.md), [`search`](search/index.md).

```python
from pyfilmweb import ClientConfig, FilmwebClient

config = ClientConfig(timeout=10.0, max_retries=3)
with FilmwebClient(config=config) as client:
    info = client.films.get_info(1211)
    print(info.title, info.year)
```

## `AsyncFilmwebClient`

`AsyncFilmwebClient(config: ClientConfig | None = None, *, http_client: httpx.AsyncClient | None = None)`

Asynchroniczny odpowiednik oparty na `httpx.AsyncClient`. Zamykaj go przez `async with` lub `await aclose()`.

```python
import asyncio
from pyfilmweb import AsyncFilmwebClient

async def main() -> None:
    async with AsyncFilmwebClient() as client:
        info, critics = await asyncio.gather(
            client.films.get_info(1211),
            client.films.get_critics_rating(1211),
        )
        print(info.title, critics.rate, critics.count)

asyncio.run(main())
```

## `ClientConfig`

`@dataclass(frozen=True, slots=True)` — konfiguracja transportu HTTP i nagłówków.

| Pole | Typ | Domyślnie | Walidacja / opis |
|---|---|---|---|
| `locale` | `str` | `"pl"` | Wysyłane jako `x-locale` i `Accept-Language` |
| `user_agent` | `str` | `DEFAULT_USER_AGENT` | Nagłówek `User-Agent` |
| `base_api_url` | `str` | `"https://www.filmweb.pl/api/v1"` | Bazowy URL REST API |
| `base_web_url` | `str` | `"https://www.filmweb.pl"` | Bazowy URL stron HTML (forum) |
| `timeout` | `float` | `15.0` | `> 0` (sekundy) |
| `max_retries` | `int` | `2` | `>= 0` (dla `429`, `500`, `502`, `503`, `504` i `TransportError`) |
| `retry_backoff` | `float` | `0.5` | `>= 0` (baza `backoff * 2**attempt`, gdy brak `Retry-After`) |

Metody: `api_headers() -> dict[str, str]`, `html_headers() -> dict[str, str]`.

## `Profession`

`StrEnum` z dozwolonymi profesjami używanymi w [`films.get_roles`](films/get_roles.md), [`persons.get_roles`](persons/get_roles.md) i [`persons.get_role_ratings`](persons/get_role_ratings.md):

| Członek | Wartość | Uwagi |
|---|---|---|
| `DIRECTOR` | `"director"` | Reżyseria |
| `SCREENWRITER` | `"screenwriter"` | Scenariusz |
| `ACTORS` | `"actors"` | Obsada aktorska |
| `VOICES` | `"voices"` | Obsada głosowa (np. filmy animowane) |
| `CINEMATOGRAPHER` | `"cinematographer"` | Zdjęcia (operator) |
| `MUSIC` | `"music"` | Muzyka |
| `PRODUCER` | `"producer"` | Produkcja |
| `MONTAGE` | `"montage"` | Montaż |
| `COSTUME_DESIGNER` | `"costumeDesigner"` | Kostiumy |
| `SOUND` | `"sound"` | Dźwięk |
| `PRODUCTION_DESIGNER` | `"productionDesigner"` | Scenografia |
| `ORIGINAL_MATERIALS` | `"originalMaterials"` | Materiały źródłowe |

## `VodItemType`

`StrEnum` dla [`vod.get_original_releases`](vod/get_original_releases.md): `FILM` (`"film"`), `SERIAL` (`"serial"`).

## Wyjątki

| Wyjątek | Dziedziczy po | Kiedy rzucany | Atrybuty |
|---|---|---|---|
| `FilmwebError` | `Exception` | Błąd sieci/transportu lub baza wyjątków | — |
| `FilmwebHTTPError` | `FilmwebError` | Odpowiedź HTTP spoza 2xx (po retry) | `status_code`, `url`, `body` |
| `FilmwebNotFoundError` | `FilmwebHTTPError` | HTTP `404` | `status_code`, `url`, `body` |
| `FilmwebRateLimitError` | `FilmwebHTTPError` | HTTP `429` (po wyczerpaniu retry) | `status_code`, `url`, `body` |
| `FilmwebResponseError` | `FilmwebError` | Niepoprawny JSON w odpowiedzi | — |

```python
from pyfilmweb import FilmwebClient, FilmwebNotFoundError

with FilmwebClient() as client:
    try:
        client.films.get_info(999999999)
    except FilmwebNotFoundError as exc:
        print(f"Nie znaleziono ({exc.status_code}): {exc.url}")
```

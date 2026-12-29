# PyFilmWeb — klient Python do Filmweb REST API (v1)

Typowany klient **synchroniczny i asynchroniczny** do nieoficjalnego, publicznego REST API serwisu **Filmweb.pl** (`https://www.filmweb.pl/api/v1`).

> **Uwaga:** API Filmweb nie jest oficjalnym, publicznie dokumentowanym kontraktem i może się zmieniać bez zapowiedzi. Wszystkie modele Pydantic używają `extra="ignore"`, dzięki czemu nowe pola po stronie serwera nie przerywają parsowania.

## Najważniejsze możliwości

- **Sync i async** (`FilmwebClient`, `AsyncFilmwebClient`) ze wspólną konfiguracją, modelami i parserami.
- **Modele Pydantic v2** (`frozen=True`, `extra="ignore"`, mapowanie `camelCase` → `snake_case`, gotowe `poster_url` / `photo_url` / `as_date` / `price_pln` / `vote_distribution`).
- **Odporny transport na `httpx`**: keep-alive, timeout, automatyczne retry z `Retry-After` i exponential backoff dla `429` oraz `5xx`, dedykowane wyjątki domenowe.
- **Bezpieczna obsługa brakujących danych**: np. `client.films.get_critics_rating(film_id)` zwraca `CriticsRating(count=0, rate=None)`, gdy API odpowie `null` lub pustym body.
- **Konfiguracja w `dataclass`** (`ClientConfig` — `frozen=True, slots=True`) i enumy `Profession`, `VodItemType`.
- **Parser HTML wątków forum** oparty na stdlib `html.parser` (bez zależności od regexów i zewnętrznych bibliotek).

## Wymagania i instalacja

- Python **>= 3.11**
- [`uv`](https://docs.astral.sh/uv/) (zalecany menedżer projektu)
- Zależności runtime: `httpx>=0.27`, `pydantic>=2.9`

```bash
uv sync
```

## Szybki start

### Klient synchroniczny

```python
from pyfilmweb import FilmwebClient

with FilmwebClient() as client:
    info = client.films.get_info(9509)  # Shrek
    rating = client.films.get_rating(9509)
    critics = client.films.get_critics_rating(9509)

    print(f"{info.title} ({info.year})")
    print(f"Plakat: {info.poster_url}")
    print(f"Społeczność: {rating.rate}/10 ({rating.count} głosów)")
    print(f"Krytycy: {critics.rate}/10 ({critics.count} ocen)")
```

Dla filmu bez ocen krytyków (np. `10117433`):

```python
with FilmwebClient() as client:
    critics = client.films.get_critics_rating(10117433)
    # CriticsRating(count=0, rate=None)
```

### Klient asynchroniczny

```python
import asyncio
from pyfilmweb import AsyncFilmwebClient

async def main() -> None:
    async with AsyncFilmwebClient() as client:
        shrek, adam = await asyncio.gather(
            client.films.get_critics_rating(9509),
            client.films.get_critics_rating(10117433),
        )
        print(shrek, adam)

asyncio.run(main())
```

### Własna konfiguracja i obsługa błędów

```python
from pyfilmweb import (
    ClientConfig,
    FilmwebClient,
    FilmwebNotFoundError,
    FilmwebRateLimitError,
    FilmwebResponseError,
)

config = ClientConfig(
    locale="pl",
    timeout=10.0,
    max_retries=3,
    retry_backoff=0.5,
)

with FilmwebClient(config=config) as client:
    try:
        info = client.films.get_info(999999999)
    except FilmwebNotFoundError:
        print("Nie znaleziono filmu")
    except FilmwebRateLimitError:
        print("Przekroczono limit zapytań po ponowieniach")
    except FilmwebResponseError as exc:
        print(f"Nieprawidłowa odpowiedź serwera: {exc}")
```

## Przegląd serwisów

Obie fasady (`FilmwebClient` i `AsyncFilmwebClient`) udostępniają te same serwisy przez kompozycję:

| Atrybut | Zakres | Liczba metod |
|---|---|---:|
| `client.films` | Filmy, seriale, oceny społeczności i krytyków, daty, role, box office, forum, rankingi | 24 |
| `client.persons` | Osoby, biografie, nagrody, filmografia, oceny filmografii | 7 |
| `client.cinema` | Kina (GeoIP, miasta, szczegóły) i seanse z linkami do biletów | 6 |
| `client.vod` | Platformy VOD, oferty filmu z cenami, top i premiery oryginalne | 4 |
| `client.tv` | Kanały TV i program telewizyjny na wybrany dzień | 3 |
| `client.search` | Wyszukiwanie globalne, autocomplete oraz po kategoriach | 5 |

## Dokumentacja

- [Referencja API (`docs/api-reference.md`)](docs/api-reference.md) — pełna lista klas, metod, parametrów, wyjątków, helperów CDN i mapowanie na endpointy Filmweb.
- [Modele Pydantic (`docs/models.md`)](docs/models.md) — pola, aliasy JSON, wartości domyślne i właściwości pochodne wszystkich modeli.
- [Architektura (`docs/architecture.md`)](docs/architecture.md) — podział modułów, decyzje `dataclass` vs `pydantic`, transport HTTP i parser forum.
- [Budowa i instalacja pakietu (`docs/packaging.md`)](docs/packaging.md) — budowanie `.whl`/`.tar.gz` (`uv build`) oraz dodanie pakietu do innego projektu (`uv add`, `pip install`, `editable`, Git).
- [Przepisy i przykłady (`docs/examples.md`)](docs/examples.md) — praktyczne scenariusze (batch async z semaforem, mockowanie w testach, VOD, repertuar kin, TV, forum).

## Gotowe skrypty demonstracyjne

```bash
uv run python examples/demo.py
uv run python examples/demo_cinema_vod.py
uv run python examples/demo_async.py
```

## Rozwój i testy

```bash
uv run ruff check .   # lint i sortowanie importów / __all__
uv run pytest -v      # testy jednostkowe (httpx.MockTransport, bez sieci)
```

## Licencja

Projekt udostępniany na licencji [MIT](LICENSE).

## Autor

**Łukasz Prokulski** — [prokulski.science](https://prokulski.science) | [GitHub](https://github.com/prokulski/PyFilmweb)

*(Projekt nie jest powiązany z serwisem Filmweb.pl ani przez niego oficjalnie wspierany.)*

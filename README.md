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

### Instalacja bezpośrednio z GitHuba

```bash
# uv — najnowsza wersja z gałęzi main:
uv add "PyFilmWeb @ git+https://github.com/prokulski/PyFilmweb.git@main"

# uv — przypięty tag wersji:
uv add "PyFilmWeb @ git+https://github.com/prokulski/PyFilmweb.git@v0.2.0"

# pip:
pip install "PyFilmWeb @ git+https://github.com/prokulski/PyFilmweb.git@main"
```

Więcej wariantów (lokalny plik `.whl`, tryb `editable`, SSH) znajdziesz w [docs/packaging.md](docs/packaging.md).

Poniżej krótkie fragmenty pokazujące główne obszary biblioteki (`film_id = 1211`, *Lista Schindlera*).

### 1. Podstawowe info, rok, kraj produkcji, gatunki i plakat

```python
from pyfilmweb import FilmwebClient

with FilmwebClient() as client:
    info = client.films.get_info(1211)
    preview = client.films.get_preview(1211)

    print(f"{info.title} ({info.year}) — oryg. {info.original_title}")
    print(f"Kraj: {', '.join(preview.country_codes)} | Gatunki: {', '.join(preview.genre_names)}")
    print(f"Czas trwania: {preview.duration} min")
    print(f"Plakat: {info.poster_url}")
```

### 2. Opis fabuły i znaczniki referencyjne (`[person=...]`, `[film=...]`)

```python
from pyfilmweb import FilmwebClient

with FilmwebClient() as client:
    desc = client.films.get_description(1211)
    if desc:
        print(desc.plain_synopsis)
        print("Referencje w opisie:", desc.synopsis_entities)
        # np. [MarkupEntity(kind='person', id=361479, label='Oskar Schindler'), ...]
```

### 3. Twórcy (reżyser, scenariusz, operator) i obsada

```python
from pyfilmweb import FilmwebClient, Profession

with FilmwebClient() as client:
    for label, prof in [
        ("Reżyseria", Profession.DIRECTOR),
        ("Scenariusz", Profession.SCREENWRITER),
        ("Zdjęcia", Profession.CINEMATOGRAPHER),
    ]:
        names = [client.persons.get_info(r.person).name for r in client.films.get_roles(1211, prof)]
        print(f"{label}: {', '.join(n for n in names if n)}")

    actors = client.films.get_roles(1211, Profession.ACTORS)
    # Uwaga: dla filmów animowanych (np. Shrek, ID 9509) użyj Profession.VOICES
    char_by_role = {
        c.role: " / ".join(c.character_names)
        for c in client.films.get_actor_characters(1211)
    }
    for role in actors[:5]:
        person = client.persons.get_info(role.person)
        print(f" - {person.name} jako {char_by_role.get(role.id, '-')}")
```

### 4. Daty premier i oceny (społeczność + krytycy)

```python
from pyfilmweb import FilmwebClient

with FilmwebClient() as client:
    dates = client.films.get_dates(1211)
    if dates.world_release_date:
        print("Premiera światowa:", dates.world_release_date.as_date, dates.world_release_date.country)

    rating = client.films.get_rating(1211)
    critics = client.films.get_critics_rating(1211)
    print(f"Społeczność: {rating.rate:.2f}/10 ({rating.count} głosów)")
    print(f"Krytycy: {critics.rate:.2f}/10 ({critics.count} ocen)")
    # Dla filmu bez ocen krytyków (np. 10117433) zwróci: CriticsRating(count=0, rate=None)
```

### 5. Forum filmu

```python
from pyfilmweb import FilmwebClient

with FilmwebClient() as client:
    for topic in client.films.get_forum_topics(1211)[:3]:
        print(f"[{topic.topic_id}] {topic.title}\n  {topic.url}")
```

### 6. Osoba (`client.persons`) i czyszczenie znaczników w biografii

```python
from pyfilmweb import FilmwebClient, Profession

with FilmwebClient() as client:
    p_info = client.persons.get_info(1852763)      # Łukasz Ronduda
    p_prev = client.persons.get_preview(1852763)
    birth = p_prev.info.birth_date if p_prev.info else None
    print(f"{p_info.name}, ur. {birth}, foto: {p_info.photo_url}")

    bios = client.persons.get_biographies(1852763)
    if bios:
        print((bios[0].plain_description or "")[:200], "...")
        print("Linkowane encje:", bios[0].description_entities[:3])

    role_ratings = client.persons.get_role_ratings(1852763, Profession.DIRECTOR)
    print("Ocenione filmy reżysera:", len(role_ratings))
```

### 7. Wyszukiwarka, kina, VOD i program TV

```python
from datetime import date
from pyfilmweb import FilmwebClient

with FilmwebClient() as client:
    # Wyszukiwarka
    hits = client.search.all("shrek").search_hits[:3]
    print([(h.type, h.id, h.display_title) for h in hits])

    # Repertuar kina (np. Kinoteka = 55)
    seances = client.cinema.get_seances(55, on_date=date.today())
    print("Seansów dziś w Kinotece:", len(seances))

    # Gdzie obejrzeć w VOD
    offers = client.vod.get_film_offers(9509)
    print("Ofert VOD dla Shreka:", len(offers))

    # Program TV (np. pierwszy kanał z listy)
    channels = client.tv.get_channels()
    guide = client.tv.get_guide(channels[0].id, on_date=date.today())
    print(f"Pozycji w {channels[0].name}: {len(guide)}")
```

### 8. Klient asynchroniczny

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
| `client.cinema` | Kina (GeoIP serwera, `lon`/`lat`, miasta, szczegóły) i seanse z linkami do biletów | 7 |
| `client.vod` | Platformy VOD, oferty filmu z cenami, top i premiery oryginalne | 4 |
| `client.tv` | Kanały TV i program telewizyjny na wybrany dzień | 3 |
| `client.search` | Wyszukiwanie globalne, autocomplete oraz po kategoriach | 5 |

## Dokumentacja

- [Referencja API (`docs/api-reference/`)](docs/api-reference/index.md) — zbiorczy indeks w stylu pandas / scikit-learn z osobnymi katalogami per domena (`films`, `persons`, `cinema`, `vod`, `tv`, `search`) oraz osobną stroną dla każdej metody i każdego modelu.
- [Modele Pydantic (`docs/api-reference/models/`)](docs/api-reference/models/index.md) — indeks wszystkich 65 modeli z polami, aliasami JSON i właściwościami pochodnymi.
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

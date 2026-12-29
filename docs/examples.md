# Przykłady i przepisy użycia

Gotowe skrypty znajdują się w katalogu [`examples/`](../examples):

- `uv run python examples/demo.py` — wyszukiwarka, film, osoba i rankingi (sync).
- `uv run python examples/demo_cinema_vod.py` — repertuar kin, oferta VOD i program TV.
- `uv run python examples/demo_async.py` — równoległe pobieranie ocen krytyków (async).

---

## 1. Masowe pobieranie ocen krytyków z limitem współbieżności

Przy większej liczbie filmów użyj `asyncio.Semaphore`, żeby nie przeciążyć API i nie wywoływać `429`:

```python
import asyncio
from pyfilmweb import AsyncFilmwebClient, CriticsRating


async def fetch_critics_batch(
    film_ids: list[int],
    concurrency: int = 5,
) -> dict[int, CriticsRating]:
    sem = asyncio.Semaphore(concurrency)
    async with AsyncFilmwebClient() as client:

        async def fetch_one(fid: int) -> tuple[int, CriticsRating]:
            async with sem:
                return fid, await client.films.get_critics_rating(fid)

        pairs = await asyncio.gather(*(fetch_one(fid) for fid in film_ids))
    return dict(pairs)


results = asyncio.run(fetch_critics_batch([9509, 10065024, 10074424, 10117433]))
for fid, cr in results.items():
    print(fid, cr.count, cr.rate)
```

---

## 2. Ocena społeczności + rozkład głosów 1–10

```python
from pyfilmweb import FilmwebClient

with FilmwebClient() as client:
    rating = client.films.get_rating(9509)
    print(f"Średnia: {rating.rate:.2f}/10 ({rating.count} głosów)")
    for score, votes in rating.vote_distribution.items():
        print(f"  {score:2d}: {votes}")
```

---

## 3. Wątki z forum filmu

```python
from pyfilmweb import FilmwebClient

with FilmwebClient() as client:
    topics = client.films.get_forum_topics(9509)
    for topic in topics[:5]:
        print(f"[{topic.topic_id}] {topic.title} -> {topic.url}")
```

---

## 4. Sprawdzenie dostępności VOD z nazwami platform i cenami w PLN

```python
from pyfilmweb import FilmwebClient

with FilmwebClient() as client:
    providers = {p.id: p.display_name for p in client.vod.get_providers("PL")}
    for offer in client.vod.get_film_offers(9509):
        name = providers.get(offer.vod_provider, f"#{offer.vod_provider}")
        prices = [
            f"{'wypożyczenie' if p.rent else ('zakup' if p.buy else 'subskrypcja')} {p.price_pln:.2f} zł"
            for p in offer.payments
            if p.price_pln is not None
        ]
        print(f"{name}: {offer.link} | {', '.join(prices) or 'w abonamencie / brak ceny'}")
```

---

## 5. Repertuar kina na konkretną datę (`datetime.date`)

```python
from datetime import date
from pyfilmweb import FilmwebClient

with FilmwebClient() as client:
    seances = client.cinema.get_seances(cinema_id=55, on_date=date.today())
    for s in seances:
        print(f"Film ID {s.film}: {s.hours} (napisy: {s.subtitles or '-'})")
```

---

## 6. Testowanie kodu z użyciem `httpx.MockTransport`

Możesz wstrzyknąć własnego `httpx.Client` / `httpx.AsyncClient` bez wykonywania zapytań sieciowych:

```python
import json
import httpx
from pyfilmweb import CriticsRating, FilmwebClient


def fake_handler(request: httpx.Request) -> httpx.Response:
    if request.url.path.endswith("/critics/rating"):
        return httpx.Response(200, content=json.dumps({"count": 12, "rate": 7.5}))
    return httpx.Response(404)


mock_http = httpx.Client(transport=httpx.MockTransport(fake_handler))
with FilmwebClient(http_client=mock_http) as client:
    assert client.films.get_critics_rating(9509) == CriticsRating(count=12, rate=7.5)
```

---

## 7. Eksport do JSON / słownika (Pydantic v2)

```python
from pyfilmweb import FilmwebClient

with FilmwebClient() as client:
    info = client.films.get_info(9509)
    print(info.model_dump(exclude_none=True))
    print(info.model_dump_json(indent=2))
```

*(Pole `poster_url` jest `@computed_field`, więc automatycznie pojawia się w `model_dump()` i `model_dump_json()`.)*

[API Reference](../index.md) / [films](index.md) / **get_box_office**

# `films.get_box_office`

Budżet produkcji i wpływy kasowe (USA, świat, rankingi).

```python
# sync
client.films.get_box_office(film_id: int) -> BoxOffice | None

# async
await client.films.get_box_office(film_id: int) -> BoxOffice | None
```

**Endpoint:** `GET /film/{film_id}/box-office`

Zwraca `None`, gdy Filmweb nie ma danych finansowych dla tytułu. Automatycznie mapuje niespójne aliasy API (`totalUSAGross`, `usaposition`).

## Parametry

| Parametr | Typ | Domyślnie | Opis |
|---|---|---|---|
| `film_id` | `int` | *wymagany* | ID filmu w Filmweb. |

## Zwracana wartość

Typ: `BoxOffice | None` — pełna dokumentacja modeli: [`BoxOffice`](../models/film.md#boxoffice).

### Pola `BoxOffice`

| Pole | Typ | Alias JSON | Domyślnie |
|---|---|---|---|
| `production_budget` | `int \| None` | `productionBudget` | `None` |
| `total_usa_gross` | `int \| None` | `totalUSAGross` | `None` |
| `total_world_gross` | `int \| None` | `totalWorldGross` | `None` |
| `still_grossing` | `bool \| None` | `stillGrossing` | `None` |
| `world_position` | `int \| None` | `worldPosition` | `None` |
| `international_position` | `int \| None` | `internationalPosition` | `None` |
| `budget_position` | `int \| None` | `budgetPosition` | `None` |
| `usa_position` | `int \| None` | `usaposition` | `None` |

## Przykład

```python
with FilmwebClient() as client:
    bo = client.films.get_box_office(9509)
    if bo:
        print(f"Budżet: {bo.production_budget}, USA: {bo.total_usa_gross}, świat: {bo.total_world_gross}")
```

## Zobacz też

- [`films.get_info`](get_info.md)
- [`films.get_rating`](get_rating.md)

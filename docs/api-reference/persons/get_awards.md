[API Reference](../index.md) / [persons](index.md) / **get_awards**

# `persons.get_awards`

Lista nagród i nominacji osoby.

```python
# sync
client.persons.get_awards(person_id: int) -> list[PersonAward]

# async
await client.persons.get_awards(person_id: int) -> list[PersonAward]
```

**Endpoint:** `GET /person/{person_id}/awards`

Każdy `PersonAward` zawiera flagę `won`, ID filmu (`film`), kategorię (`category`), nagrodę (`award`) oraz organizację (`organization`).

## Parametry

| Parametr | Typ | Domyślnie | Opis |
|---|---|---|---|
| `person_id` | `int` | *wymagany* | ID osoby w Filmweb. |

## Zwracana wartość

Typ: `list[PersonAward]` — pełna dokumentacja modeli: [`PersonAward`](../models/person.md#personaward), [`AwardCategory`](../models/person.md#awardcategory), [`AwardRef`](../models/person.md#awardref), [`AwardOrganization`](../models/person.md#awardorganization).

### Pola `PersonAward`

| Pole | Typ | Alias JSON | Domyślnie |
|---|---|---|---|
| `won` | `bool \| None` | auto (camelCase) | `None` |
| `film` | `int \| None` | auto (camelCase) | `None` |
| `category` | `AwardCategory \| None` | auto (camelCase) | `None` |
| `award` | `AwardRef \| None` | auto (camelCase) | `None` |
| `organization` | `AwardOrganization \| None` | auto (camelCase) | `None` |

## Przykład

```python
with FilmwebClient() as client:
    for a in client.persons.get_awards(1852763):
        status = "wygrana" if a.won else "nominacja"
        print(f"[{status}] {a.award.name if a.award else '-'} — {a.category.name if a.category else '-'}")
```

## Zobacz też

- [`films.get_festivals`](../films/get_festivals.md)

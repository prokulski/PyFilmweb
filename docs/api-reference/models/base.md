[API Reference](../index.md) / [models](index.md) / **base**

# Bazowe i znaczniki

Wspólna klasa bazowa modeli Pydantic, helper dat `YYYYMMDD` oraz modele parsera znaczników Filmweb.

## Modele w tym module

| Model | Opis |
|---|---|
| [`FilmwebModel`](#filmwebmodel) | Bazowy model (`alias_generator=to_camel`, `populate_by_name=True`, `extra="ignore"`, `frozen=True`). |
| [`MarkupEntity`](#markupentity) | Encja referencyjna wyodrębniona ze znacznika `[typ=id]etykieta[/typ]`. |
| [`ParsedText`](#parsedtext) | Tekst oczyszczony ze znaczników wraz z listą znalezionych `MarkupEntity`. |

## `FilmwebModel`

Bazowy model (`alias_generator=to_camel`, `populate_by_name=True`, `extra="ignore"`, `frozen=True`).

| Pole | Typ | Alias JSON | Domyślnie |
|---|---|---|---|

## `MarkupEntity`

Encja referencyjna wyodrębniona ze znacznika `[typ=id]etykieta[/typ]`.

| Pole | Typ | Alias JSON | Domyślnie |
|---|---|---|---|
| `kind` | `str` | auto (camelCase) | *wymagane* |
| `id` | `int` | auto (camelCase) | *wymagane* |
| `label` | `str` | auto (camelCase) | *wymagane* |

## `ParsedText`

Tekst oczyszczony ze znaczników wraz z listą znalezionych `MarkupEntity`.

| Pole | Typ | Alias JSON | Domyślnie |
|---|---|---|---|
| `text` | `str` | auto (camelCase) | `''` |
| `entities` | `list[MarkupEntity]` | auto (camelCase) | `list()` |

## `parse_date_int`

`parse_date_int(value: int | None) -> datetime.date | None`

Konwertuje datę Filmweb w formacie `YYYYMMDD` (np. `20010422`) na `datetime.date`. Dla wartości `None` lub niepoprawnych zwraca `None`.

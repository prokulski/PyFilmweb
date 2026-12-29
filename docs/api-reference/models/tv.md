[API Reference](../index.md) / [models](index.md) / **tv**

# Program TV

Modele odpowiedzi dla `client.tv`.

## Modele w tym module

| Model | Opis |
|---|---|
| [`TvChannel`](#tvchannel) | Kanał telewizyjny (`/channels`, `/popular-channels`). |
| [`TvProgram`](#tvprogram) | Pozycja ramówki kanału (`/channels/{channelId}/tv-guide`). |

## `TvChannel`

Kanał telewizyjny (`/channels`, `/popular-channels`).

| Pole | Typ | Alias JSON | Domyślnie |
|---|---|---|---|
| `id` | `int` | auto (camelCase) | *wymagane* |
| `name` | `str` | auto (camelCase) | *wymagane* |
| `alternative_name` | `str \| None` | `alternativeName` | `None` |
| `logo` | `str \| None` | auto (camelCase) | `None` |
| `start_day_hour` | `int \| None` | `startDayHour` | `None` |

## `TvProgram`

Pozycja ramówki kanału (`/channels/{channelId}/tv-guide`).

| Pole | Typ | Alias JSON | Domyślnie |
|---|---|---|---|
| `channel` | `int \| None` | auto (camelCase) | `None` |
| `title` | `str` | auto (camelCase) | *wymagane* |
| `description` | `str \| None` | auto (camelCase) | `None` |
| `notes` | `str \| None` | auto (camelCase) | `None` |
| `duration` | `int \| None` | auto (camelCase) | `None` |
| `zoned_start_time` | `datetime \| None` | `zonedStartTime` | `None` |
| `type` | `int \| None` | auto (camelCase) | `None` |
| `film` | `int \| None` | auto (camelCase) | `None` |
| `serial` | `int \| None` | auto (camelCase) | `None` |
| `rate` | `float \| None` | auto (camelCase) | `None` |

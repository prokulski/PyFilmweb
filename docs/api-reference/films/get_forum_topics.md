[API Reference](../index.md) / [films](index.md) / **get_forum_topics**

# `films.get_forum_topics`

Lista aktywnych wątków dyskusji z forum filmu.

```python
# sync
client.films.get_forum_topics(film_path_or_id: str | int) -> list[ForumTopic]

# async
await client.films.get_forum_topics(film_path_or_id: str | int) -> list[ForumTopic]
```

**Endpoint:** `HTML GET /film/{slug}/discussion`

Ponieważ `/api/v1` nie wystawia forum jako JSON, metoda pobiera stronę HTML i parsuje ją przez `html.parser`. Jeśli podasz `film_id` (`int`, nie `bool`), najpierw wywoła `get_info` do zbudowania URL-a.

## Parametry

| Parametr | Typ | Domyślnie | Opis |
|---|---|---|---|
| `film_path_or_id` | `str \| int` | *wymagany* | ID filmu (`int`) lub ścieżka względna / slug (np. `/film/Lista+Schindlera-1993-1211`). |

## Zwracana wartość

Typ: `list[ForumTopic]` — pełna dokumentacja modeli: [`ForumTopic`](../models/film.md#forumtopic).

### Pola `ForumTopic`

| Pole | Typ | Alias JSON | Domyślnie |
|---|---|---|---|
| `topic_id` | `int` | `topicId` | *wymagane* |
| `title` | `str` | auto (camelCase) | *wymagane* |
| `url` | `str` | auto (camelCase) | *wymagane* |

## Przykład

```python
with FilmwebClient() as client:
    for topic in client.films.get_forum_topics(1211)[:5]:
        print(f"[{topic.topic_id}] {topic.title}")
        print(" ", topic.url)
```

## Zobacz też

- [`films.get_info`](get_info.md)

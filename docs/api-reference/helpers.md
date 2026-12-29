[API Reference](index.md) / **helpers**

# Helpery CDN i parser znaczników

## Budowanie URL-i CDN (`fwcdn.pl`)

Wszystkie funkcje zwracają `None` dla pustej ścieżki lub `None`, a pełne URL-e (`http://`, `https://`) przepuszczają bez zmian. Brakujący początkowy `/` jest dodawany automatycznie. Parametr `size` przyjmuje wyłącznie `1`, `2` lub `3` (inna wartość rzuca `ValueError`).

### `get_poster_url`
`get_poster_url(poster_path: str | None, size: int = 3) -> str | None` — URL plakatu filmu (`https://fwcdn.pl/fpo`).
```python
from pyfilmweb import get_poster_url

get_poster_url("/12/11/1211/7876866_1.$.jpg", size=3)
# 'https://fwcdn.pl/fpo/12/11/1211/7876866_1.3.jpg'
```

### `get_person_photo_url`
`get_person_photo_url(photo_path: str | None, size: int = 2) -> str | None` — URL zdjęcia osoby (`https://fwcdn.pl/ppo`).
```python
from pyfilmweb import get_person_photo_url

get_person_photo_url("/27/63/1852763/480929.$.jpg", size=2)
```

### `get_photo_url`
`get_photo_url(source_path: str | None, size: int = 1) -> str | None` — URL kadru / zdjęcia z galerii (`https://fwcdn.pl/fph`).
```python
from pyfilmweb import get_photo_url

get_photo_url("/95/09/9509/172208_4.$.jpg", size=2)
```

### `get_video_stream_url`
`get_video_stream_url(source_path: str | None) -> str | None` — bezpośredni URL strumienia wideo (`https://fwcdn.pl/video`).
```python
from pyfilmweb import get_video_stream_url

get_video_stream_url("/path/to/file.mp4")
```

## Parser znaczników tekstowych Filmweb

Opisy filmów i biografie osób zawierają znaczniki referencyjne typu `[person=361479]Oskar Schindler[/person]` lub `[film=662784]Performer[/film]`.

### `parse_markup`
`parse_markup(text: str | None) -> ParsedText`

Usuwa znaczniki `[typ=id]etykieta[/typ]` i zwraca [`ParsedText`](models/base.md#parsedtext) z czystym `text` oraz listą [`MarkupEntity`](models/base.md#markupentity) (`kind`, `id`, `label`).

```python
from pyfilmweb import parse_markup

raw = "[person=361479]Oskar Schindler[/person] w filmie [film=1211]Lista Schindlera[/film]."
parsed = parse_markup(raw)
print(parsed.text)      # "Oskar Schindler w filmie Lista Schindlera."
print(parsed.entities)  # [MarkupEntity(kind='person', id=361479, ...), MarkupEntity(kind='film', id=1211, ...)]
```

### `strip_markup`
`strip_markup(text: str | None) -> str`

Zwraca sam tekst oczyszczony ze znaczników (skrót od `parse_markup(text).text`).

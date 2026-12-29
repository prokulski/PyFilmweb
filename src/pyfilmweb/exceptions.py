"""Wyjątki domenowe klienta Filmweb API."""


class FilmwebError(Exception):
    """Bazowy wyjątek dla wszystkich błędów biblioteki PyFilmWeb."""


class FilmwebHTTPError(FilmwebError):
    """Błąd zwrócony przez serwer HTTP."""

    def __init__(self, status_code: int, url: str, body: str = "") -> None:
        self.status_code = status_code
        self.url = url
        self.body = body
        preview = f": {body[:200]}" if body else ""
        super().__init__(f"HTTP {status_code} for {url}{preview}")


class FilmwebNotFoundError(FilmwebHTTPError):
    """Zasób nie istnieje (HTTP 404)."""


class FilmwebRateLimitError(FilmwebHTTPError):
    """Przekroczono limit zapytań (HTTP 429)."""


class FilmwebResponseError(FilmwebError):
    """Niepoprawna lub nieoczekiwana odpowiedź serwera (np. uszkodzony JSON)."""

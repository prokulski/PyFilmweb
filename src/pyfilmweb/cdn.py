"""Pomocnicze funkcje budowania adresów URL w CDN Filmweb (fwcdn.pl)."""

from .config import CDN_REPOS


def _build_cdn_url(repo: str, path: str | None, size: int | None = None) -> str | None:
    if not path:
        return None
    if path.startswith(("http://", "https://")):
        return path
    if repo not in CDN_REPOS:
        raise ValueError(f"Unknown CDN repo: {repo!r}")

    formatted = path if path.startswith("/") else f"/{path}"
    if size is not None:
        if size not in (1, 2, 3):
            raise ValueError(f"CDN image size must be 1, 2, or 3, got {size!r}")
        formatted = formatted.replace("$", str(size))
    return f"{CDN_REPOS[repo]}{formatted}"


def get_poster_url(poster_path: str | None, size: int = 3) -> str | None:
    """Zamienia ścieżkę plakatu filmu na pełny URL CDN (rozmiar 1-3)."""
    return _build_cdn_url("film_poster", poster_path, size=size)


def get_person_photo_url(photo_path: str | None, size: int = 2) -> str | None:
    """Zamienia ścieżkę zdjęcia osoby na pełny URL CDN (rozmiar 1-3)."""
    return _build_cdn_url("person_photo", photo_path, size=size)


def get_photo_url(source_path: str | None, size: int = 1) -> str | None:
    """Zamienia ścieżkę kadru/zdjęcia z galerii filmu na pełny URL CDN (rozmiar 1-3)."""
    return _build_cdn_url("film_still", source_path, size=size)


def get_video_stream_url(source_path: str | None) -> str | None:
    """Zamienia ścieżkę wideo na bezpośredni URL strumienia MP4 w CDN."""
    return _build_cdn_url("video_stream", source_path)

"""Modele Pydantic dla kanałów i programu telewizyjnego."""

from datetime import datetime

from .base import FilmwebModel


class TvChannel(FilmwebModel):
    """Kanał telewizyjny (/channels)."""

    id: int
    name: str
    alternative_name: str | None = None
    logo: str | None = None
    start_day_hour: int | None = None


class TvProgram(FilmwebModel):
    """Pozycja programu telewizyjnego (/channels/{channelId}/tv-guide)."""

    channel: int | None = None
    title: str
    description: str | None = None
    notes: str | None = None
    duration: int | None = None
    zoned_start_time: datetime | None = None
    type: int | None = None
    film: int | None = None
    serial: int | None = None
    rate: float | None = None

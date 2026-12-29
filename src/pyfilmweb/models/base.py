"""Bazowy model Pydantic i wspólne helpery dla odpowiedzi Filmweb API."""

from datetime import date

from pydantic import BaseModel, ConfigDict, Field
from pydantic.alias_generators import to_camel


def parse_date_int(value: int | None) -> date | None:
    """Konwertuje datę Filmweb w formacie YYYYMMDD (int) na obiekt date."""
    if not value:
        return None
    raw = str(value)
    if len(raw) != 8 or not raw.isdigit():
        return None
    try:
        return date(int(raw[0:4]), int(raw[4:6]), int(raw[6:8]))
    except ValueError:
        return None


class FilmwebModel(BaseModel):
    """Bazowy model dla wszystkich odpowiedzi JSON z Filmweb API."""

    model_config = ConfigDict(
        alias_generator=to_camel,
        populate_by_name=True,
        extra="ignore",
        frozen=True,
    )


class MarkupEntity(FilmwebModel):
    """Encja referencyjna wyodrębniona ze znacznika Filmweb, np. [person=361479]Oskar[/person]."""

    kind: str
    id: int
    label: str


class ParsedText(FilmwebModel):
    """Tekst oczyszczony ze znaczników Filmweb wraz z listą znalezionych referencji."""

    text: str = ""
    entities: list[MarkupEntity] = Field(default_factory=list)

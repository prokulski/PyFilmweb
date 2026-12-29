"""Parser znaczników referencyjnych Filmweb (np. [person=361479]Oskar Schindler[/person])."""

import re

from ..models.base import MarkupEntity, ParsedText

_MARKUP_TAG_RE = re.compile(r"\[([a-zA-Z_][a-zA-Z0-9_]*)=(\d+)\](.*?)\[/\1\]", re.DOTALL)


def parse_markup(text: str | None) -> ParsedText:
    """Usuwa znaczniki [typ=id]etykieta[/typ] i zwraca czysty tekst oraz listę referencji."""
    if not text:
        return ParsedText(text="", entities=[])

    entities: list[MarkupEntity] = []

    def _replace(match: re.Match[str]) -> str:
        kind, entity_id, label = match.group(1).lower(), int(match.group(2)), match.group(3)
        entities.append(MarkupEntity(kind=kind, id=entity_id, label=label))
        return label

    cleaned = _MARKUP_TAG_RE.sub(_replace, text)
    return ParsedText(text=cleaned, entities=entities)


def strip_markup(text: str | None) -> str:
    """Zwraca tekst oczyszczony ze znaczników referencyjnych Filmweb."""
    return parse_markup(text).text

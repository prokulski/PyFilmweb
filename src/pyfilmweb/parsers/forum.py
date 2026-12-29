"""Parser HTML wątków forum filmowego oparty na stdlib html.parser."""

import html
import re
import urllib.parse
from html.parser import HTMLParser

from ..config import BASE_WEB_URL
from ..models.film import ForumTopic

_TOPIC_HREF_RE = re.compile(r"^/film/[^/]+/discussion/[^,]+,(\d+)$")


class _ForumTopicHTMLParser(HTMLParser):
    def __init__(self, base_web_url: str) -> None:
        super().__init__(convert_charrefs=False)
        self._base_web_url = base_web_url.rstrip("/")
        self._current_href: str | None = None
        self._current_topic_id: int | None = None
        self._text_parts: list[str] = []
        self.topics: list[ForumTopic] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag != "a":
            return
        attr_map = dict(attrs)
        classes = (attr_map.get("class") or "").split()
        href = attr_map.get("href") or ""
        if "forumTopic__title" not in classes:
            return
        match = _TOPIC_HREF_RE.match(href)
        if not match:
            return
        self._current_href = href
        self._current_topic_id = int(match.group(1))
        self._text_parts = []

    def handle_data(self, data: str) -> None:
        if self._current_topic_id is not None:
            self._text_parts.append(data)

    def handle_entityref(self, name: str) -> None:
        if self._current_topic_id is not None:
            self._text_parts.append(f"&{name};")

    def handle_charref(self, name: str) -> None:
        if self._current_topic_id is not None:
            self._text_parts.append(f"&#{name};")

    def handle_endtag(self, tag: str) -> None:
        if tag != "a" or self._current_topic_id is None or self._current_href is None:
            return
        title = html.unescape("".join(self._text_parts)).strip()
        self.topics.append(
            ForumTopic(
                topic_id=self._current_topic_id,
                title=title,
                url=f"{self._base_web_url}{self._current_href}",
            )
        )
        self._current_href = None
        self._current_topic_id = None
        self._text_parts = []


def build_forum_path(path_or_slug: str) -> str:
    """Normalizuje ścieżkę do strony dyskusji filmu."""
    return path_or_slug if "/discussion" in path_or_slug else f"{path_or_slug}/discussion"


def build_forum_path_from_info(film_id: int, title: str | None, year: int | None) -> str:
    """Buduje ścieżkę URL dyskusji filmu na podstawie metadanych."""
    title_slug = urllib.parse.quote_plus(title or "")
    return f"/film/{title_slug}-{year or ''}-{film_id}/discussion"


def parse_forum_topics(html_content: str, base_web_url: str = BASE_WEB_URL) -> list[ForumTopic]:
    """Wyciąga wątki dyskusji ze strony HTML forum filmu."""
    parser = _ForumTopicHTMLParser(base_web_url=base_web_url)
    parser.feed(html_content)
    parser.close()
    return parser.topics

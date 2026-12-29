"""Konfiguracja klienta i stałe domenowe Filmweb API."""

from dataclasses import dataclass
from enum import StrEnum

BASE_API_URL = "https://www.filmweb.pl/api/v1"
BASE_WEB_URL = "https://www.filmweb.pl"

DEFAULT_USER_AGENT = (
    "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
)

CDN_REPOS: dict[str, str] = {
    "film_poster": "https://fwcdn.pl/fpo",
    "person_photo": "https://fwcdn.pl/ppo",
    "character_photo": "https://fwcdn.pl/cpo",
    "film_still": "https://fwcdn.pl/fph",
    "user_avatar": "https://fwcdn.pl/user",
    "award": "https://fwcdn.pl/award",
    "news": "https://fwcdn.pl/nph",
    "video_stream": "https://fwcdn.pl/video",
    "web_video": "https://fwcdn.pl/webv",
}


class Profession(StrEnum):
    """Dozwolone profesje w rolach filmowych i filmografii osoby."""

    DIRECTOR = "director"
    SCREENWRITER = "screenwriter"
    ACTORS = "actors"
    VOICES = "voices"
    CINEMATOGRAPHER = "cinematographer"
    MUSIC = "music"
    PRODUCER = "producer"
    MONTAGE = "montage"
    COSTUME_DESIGNER = "costumeDesigner"
    SOUND = "sound"
    PRODUCTION_DESIGNER = "productionDesigner"
    ORIGINAL_MATERIALS = "originalMaterials"


class VodItemType(StrEnum):
    """Typ tytułu w kalendarzu premier VOD."""

    FILM = "film"
    SERIAL = "serial"


@dataclass(frozen=True, slots=True)
class ClientConfig:
    """Konfiguracja transportu HTTP i nagłówków dla klientów Filmweb."""

    locale: str = "pl"
    user_agent: str = DEFAULT_USER_AGENT
    base_api_url: str = BASE_API_URL
    base_web_url: str = BASE_WEB_URL
    timeout: float = 15.0
    max_retries: int = 2
    retry_backoff: float = 0.5

    def __post_init__(self) -> None:
        if self.timeout <= 0:
            raise ValueError("timeout must be > 0")
        if self.max_retries < 0:
            raise ValueError("max_retries must be >= 0")
        if self.retry_backoff < 0:
            raise ValueError("retry_backoff must be >= 0")

    def api_headers(self) -> dict[str, str]:
        return {
            "User-Agent": self.user_agent,
            "Accept": "application/json, text/plain, */*",
            "x-locale": self.locale,
        }

    def html_headers(self) -> dict[str, str]:
        return {
            "User-Agent": self.user_agent,
            "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
            "Accept-Language": f"{self.locale},en-US;q=0.7,en;q=0.3",
        }

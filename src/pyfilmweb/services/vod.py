"""Serwis domenowy platform i oferty VOD."""

from datetime import date

from ..config import VodItemType
from ..models.vod import VodOffer, VodOriginalRelease, VodProvider, VodTopItem
from ..transport import AsyncTransport, SyncTransport, normalize_date
from ._common import as_model_list, enum_value


class VodService:
    """Synchroniczny dostęp do platform i ofert VOD."""

    def __init__(self, transport: SyncTransport) -> None:
        self._t = transport

    def get_providers(self, country_code: str = "PL") -> list[VodProvider]:
        data = self._t.get_json("/vod/providers/list", {"countryCode": country_code})
        return as_model_list(VodProvider, data)

    def get_film_offers(self, film_id: int) -> list[VodOffer]:
        return as_model_list(VodOffer, self._t.get_json(f"/vod/film/{film_id}/providers/list"))

    def get_top(
        self,
        date_from: date | str,
        date_until: date | str,
        country_code: str = "PL",
    ) -> list[VodTopItem]:
        data = self._t.get_json(
            "/vod/top",
            {
                "from": normalize_date(date_from),
                "until": normalize_date(date_until),
                "countryCode": country_code,
            },
        )
        return as_model_list(VodTopItem, data)

    def get_original_releases(
        self,
        item_type: VodItemType | str = VodItemType.FILM,
        date_from: date | str | None = None,
        date_until: date | str | None = None,
        country: str = "PL",
    ) -> list[VodOriginalRelease]:
        data = self._t.get_json(
            "/vod/originals/releases",
            {
                "type": enum_value(item_type),
                "country": country,
                "from": normalize_date(date_from, default_today=True),
                "until": normalize_date(date_until, default_today=True),
            },
        )
        return as_model_list(VodOriginalRelease, data)


class AsyncVodService:
    """Asynchroniczny dostęp do platform i ofert VOD."""

    def __init__(self, transport: AsyncTransport) -> None:
        self._t = transport

    async def get_providers(self, country_code: str = "PL") -> list[VodProvider]:
        data = await self._t.get_json("/vod/providers/list", {"countryCode": country_code})
        return as_model_list(VodProvider, data)

    async def get_film_offers(self, film_id: int) -> list[VodOffer]:
        data = await self._t.get_json(f"/vod/film/{film_id}/providers/list")
        return as_model_list(VodOffer, data)

    async def get_top(
        self,
        date_from: date | str,
        date_until: date | str,
        country_code: str = "PL",
    ) -> list[VodTopItem]:
        data = await self._t.get_json(
            "/vod/top",
            {
                "from": normalize_date(date_from),
                "until": normalize_date(date_until),
                "countryCode": country_code,
            },
        )
        return as_model_list(VodTopItem, data)

    async def get_original_releases(
        self,
        item_type: VodItemType | str = VodItemType.FILM,
        date_from: date | str | None = None,
        date_until: date | str | None = None,
        country: str = "PL",
    ) -> list[VodOriginalRelease]:
        data = await self._t.get_json(
            "/vod/originals/releases",
            {
                "type": enum_value(item_type),
                "country": country,
                "from": normalize_date(date_from, default_today=True),
                "until": normalize_date(date_until, default_today=True),
            },
        )
        return as_model_list(VodOriginalRelease, data)

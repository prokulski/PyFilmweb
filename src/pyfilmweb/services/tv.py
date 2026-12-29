"""Serwis domenowy kanałów i programu telewizyjnego."""

from datetime import date

from ..models.tv import TvChannel, TvProgram
from ..transport import AsyncTransport, SyncTransport, normalize_date
from ._common import as_model_list


class TvService:
    """Synchroniczny dostęp do programu TV."""

    def __init__(self, transport: SyncTransport) -> None:
        self._t = transport

    def get_channels(self) -> list[TvChannel]:
        return as_model_list(TvChannel, self._t.get_json("/channels"))

    def get_popular_channels(self) -> list[TvChannel]:
        return as_model_list(TvChannel, self._t.get_json("/popular-channels"))

    def get_guide(self, channel_id: int, on_date: date | str | None = None) -> list[TvProgram]:
        date_str = normalize_date(on_date, default_today=True)
        data = self._t.get_json(f"/channels/{channel_id}/tv-guide", {"date": date_str})
        return as_model_list(TvProgram, data)


class AsyncTvService:
    """Asynchroniczny dostęp do programu TV."""

    def __init__(self, transport: AsyncTransport) -> None:
        self._t = transport

    async def get_channels(self) -> list[TvChannel]:
        return as_model_list(TvChannel, await self._t.get_json("/channels"))

    async def get_popular_channels(self) -> list[TvChannel]:
        return as_model_list(TvChannel, await self._t.get_json("/popular-channels"))

    async def get_guide(
        self,
        channel_id: int,
        on_date: date | str | None = None,
    ) -> list[TvProgram]:
        date_str = normalize_date(on_date, default_today=True)
        data = await self._t.get_json(f"/channels/{channel_id}/tv-guide", {"date": date_str})
        return as_model_list(TvProgram, data)

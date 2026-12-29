"""Serwis domenowy osób / twórców."""

from typing import Any

from ..config import Profession
from ..models.person import PersonInfo, PersonPreview, PersonRoleRating
from ..transport import AsyncTransport, SyncTransport
from ._common import as_model, as_model_list, enum_value


class PersonsService:
    """Synchroniczny dostęp do danych o osobach i ich filmografii."""

    def __init__(self, transport: SyncTransport) -> None:
        self._t = transport

    def get_info(self, person_id: int) -> PersonInfo:
        return as_model(PersonInfo, self._t.get_json(f"/person/{person_id}/info"))

    def get_preview(self, person_id: int) -> PersonPreview:
        return as_model(PersonPreview, self._t.get_json(f"/person/{person_id}/preview"))

    def get_biographies(self, person_id: int) -> list[dict[str, Any]]:
        return self._t.get_json(f"/person/{person_id}/biographies") or []

    def get_awards(self, person_id: int) -> list[dict[str, Any]]:
        return self._t.get_json(f"/person/{person_id}/awards") or []

    def get_counters(self, person_id: int) -> dict[str, Any]:
        return self._t.get_json(f"/person/{person_id}/counters") or {}

    def get_roles(
        self,
        person_id: int,
        profession: Profession | str = Profession.DIRECTOR,
    ) -> list[dict[str, Any]]:
        prof = enum_value(profession)
        return self._t.get_json(f"/person/{person_id}/roles/{prof}") or []

    def get_role_ratings(
        self,
        person_id: int,
        profession: Profession | str = Profession.DIRECTOR,
    ) -> list[PersonRoleRating]:
        prof = enum_value(profession)
        data = self._t.get_json(f"/person/{person_id}/roles/{prof}/ratings")
        return as_model_list(PersonRoleRating, data)


class AsyncPersonsService:
    """Asynchroniczny dostęp do danych o osobach i ich filmografii."""

    def __init__(self, transport: AsyncTransport) -> None:
        self._t = transport

    async def get_info(self, person_id: int) -> PersonInfo:
        return as_model(PersonInfo, await self._t.get_json(f"/person/{person_id}/info"))

    async def get_preview(self, person_id: int) -> PersonPreview:
        return as_model(PersonPreview, await self._t.get_json(f"/person/{person_id}/preview"))

    async def get_biographies(self, person_id: int) -> list[dict[str, Any]]:
        return await self._t.get_json(f"/person/{person_id}/biographies") or []

    async def get_awards(self, person_id: int) -> list[dict[str, Any]]:
        return await self._t.get_json(f"/person/{person_id}/awards") or []

    async def get_counters(self, person_id: int) -> dict[str, Any]:
        return await self._t.get_json(f"/person/{person_id}/counters") or {}

    async def get_roles(
        self,
        person_id: int,
        profession: Profession | str = Profession.DIRECTOR,
    ) -> list[dict[str, Any]]:
        prof = enum_value(profession)
        return await self._t.get_json(f"/person/{person_id}/roles/{prof}") or []

    async def get_role_ratings(
        self,
        person_id: int,
        profession: Profession | str = Profession.DIRECTOR,
    ) -> list[PersonRoleRating]:
        prof = enum_value(profession)
        data = await self._t.get_json(f"/person/{person_id}/roles/{prof}/ratings")
        return as_model_list(PersonRoleRating, data)

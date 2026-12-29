"""Serwis domenowy osób / twórców."""

from ..config import Profession
from ..models.person import (
    PersonAward,
    PersonBiography,
    PersonCounters,
    PersonInfo,
    PersonPreview,
    PersonRole,
    PersonRoleRating,
)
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

    def get_biographies(self, person_id: int) -> list[PersonBiography]:
        return as_model_list(PersonBiography, self._t.get_json(f"/person/{person_id}/biographies"))

    def get_awards(self, person_id: int) -> list[PersonAward]:
        return as_model_list(PersonAward, self._t.get_json(f"/person/{person_id}/awards"))

    def get_counters(self, person_id: int) -> PersonCounters:
        return as_model(PersonCounters, self._t.get_json(f"/person/{person_id}/counters") or {})

    def get_roles(
        self,
        person_id: int,
        profession: Profession | str = Profession.DIRECTOR,
    ) -> list[PersonRole]:
        prof = enum_value(profession)
        return as_model_list(PersonRole, self._t.get_json(f"/person/{person_id}/roles/{prof}"))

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

    async def get_biographies(self, person_id: int) -> list[PersonBiography]:
        data = await self._t.get_json(f"/person/{person_id}/biographies")
        return as_model_list(PersonBiography, data)

    async def get_awards(self, person_id: int) -> list[PersonAward]:
        return as_model_list(PersonAward, await self._t.get_json(f"/person/{person_id}/awards"))

    async def get_counters(self, person_id: int) -> PersonCounters:
        data = await self._t.get_json(f"/person/{person_id}/counters") or {}
        return as_model(PersonCounters, data)

    async def get_roles(
        self,
        person_id: int,
        profession: Profession | str = Profession.DIRECTOR,
    ) -> list[PersonRole]:
        prof = enum_value(profession)
        data = await self._t.get_json(f"/person/{person_id}/roles/{prof}")
        return as_model_list(PersonRole, data)

    async def get_role_ratings(
        self,
        person_id: int,
        profession: Profession | str = Profession.DIRECTOR,
    ) -> list[PersonRoleRating]:
        prof = enum_value(profession)
        data = await self._t.get_json(f"/person/{person_id}/roles/{prof}/ratings")
        return as_model_list(PersonRoleRating, data)

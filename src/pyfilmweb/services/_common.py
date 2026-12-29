"""Wspólne helpery walidacji odpowiedzi w serwisach domenowych."""

from enum import StrEnum
from typing import Any, TypeVar

from pydantic import BaseModel

ModelT = TypeVar("ModelT", bound=BaseModel)


def as_model(model_cls: type[ModelT], data: Any) -> ModelT:
    return model_cls.model_validate(data)


def as_optional_model(model_cls: type[ModelT], data: Any) -> ModelT | None:
    if not data:
        return None
    return model_cls.model_validate(data)


def as_model_list(model_cls: type[ModelT], data: Any) -> list[ModelT]:
    if not data:
        return []
    return [model_cls.model_validate(item) for item in data]


def enum_value(value: StrEnum | str) -> str:
    return value.value if isinstance(value, StrEnum) else value

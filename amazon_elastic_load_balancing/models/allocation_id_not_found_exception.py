from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AllocationIdNotFoundException(SdkBaseModel):
    message: Optional[str] = Field(default=UNSET, alias="Message")


class AllocationIdNotFoundExceptionDict(TypedDict):
    message: NotRequired[str]

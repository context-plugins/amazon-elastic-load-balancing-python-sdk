from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Cipher(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the cipher."""

    priority: Optional[int] = Field(default=UNSET, alias="Priority")
    """The priority of the cipher."""


class CipherDict(TypedDict):
    name: NotRequired[str]
    priority: NotRequired[int]

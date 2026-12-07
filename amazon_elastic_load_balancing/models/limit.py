from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Limit(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the limit."""

    max: Optional[str] = Field(default=UNSET, alias="Max")
    """The maximum value of the limit."""


class LimitDict(TypedDict):
    name: NotRequired[str]
    max: NotRequired[str]

from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class QueryStringKeyValuePair(SdkBaseModel):
    key: Optional[str] = Field(default=UNSET, alias="Key")
    """The key. You can omit the key."""

    value: Optional[str] = Field(default=UNSET, alias="Value")
    """The value."""


class QueryStringKeyValuePairDict(TypedDict):
    key: NotRequired[str]
    value: NotRequired[str]

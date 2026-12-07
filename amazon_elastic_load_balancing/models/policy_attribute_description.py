from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PolicyAttributeDescription(SdkBaseModel):
    attribute_name: Optional[str] = Field(default=UNSET, alias="AttributeName")
    """The name of the attribute."""

    attribute_value: Optional[str] = Field(default=UNSET, alias="AttributeValue")
    """The value of the attribute."""


class PolicyAttributeDescriptionDict(TypedDict):
    attribute_name: NotRequired[str]
    attribute_value: NotRequired[str]

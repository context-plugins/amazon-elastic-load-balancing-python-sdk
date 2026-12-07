from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .listener_attribute import ListenerAttribute, ListenerAttributeDict


class DescribeListenerAttributesOutput(SdkBaseModel):
    attributes: Optional[list[ListenerAttribute]] = Field(default=UNSET, alias="Attributes")
    """Information about the listener attributes."""


class DescribeListenerAttributesOutputDict(TypedDict):
    attributes: NotRequired[list[ListenerAttributeDict]]

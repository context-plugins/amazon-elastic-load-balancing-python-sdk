from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .listener_attribute import ListenerAttribute, ListenerAttributeDict


class ModifyListenerAttributesInput(SdkBaseModel):
    listener_arn: str = Field(alias="ListenerArn")
    """The Amazon Resource Name (ARN) of the listener."""

    attributes: list[ListenerAttribute] = Field(alias="Attributes")
    """The listener attributes."""


class ModifyListenerAttributesInputDict(TypedDict):
    listener_arn: str
    attributes: list[ListenerAttributeDict]

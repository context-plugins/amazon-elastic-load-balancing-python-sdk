from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .listener_attribute import ListenerAttribute, ListenerAttributeDict


class ActionModifyListenerAttributesRequest(SdkBaseModel):
    action: Literal["ModifyListenerAttributes"] = Field(default="ModifyListenerAttributes", alias="Action")
    version: Literal["2015-12-01"] = Field(default="2015-12-01", alias="Version")
    listener_arn: str = Field(alias="ListenerArn")
    """The Amazon Resource Name (ARN) of the listener."""

    attributes: list[ListenerAttribute] = Field(alias="Attributes")
    """The listener attributes."""


class ActionModifyListenerAttributesRequestDict(TypedDict):
    action: Literal["ModifyListenerAttributes"]
    version: Literal["2015-12-01"]
    listener_arn: str
    attributes: list[ListenerAttributeDict]

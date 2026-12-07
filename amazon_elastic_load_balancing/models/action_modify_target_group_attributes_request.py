from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .target_group_attribute import TargetGroupAttribute, TargetGroupAttributeDict


class ActionModifyTargetGroupAttributesRequest(SdkBaseModel):
    action: Literal["ModifyTargetGroupAttributes"] = Field(default="ModifyTargetGroupAttributes", alias="Action")
    version: Literal["2015-12-01"] = Field(default="2015-12-01", alias="Version")
    target_group_arn: str = Field(alias="TargetGroupArn")
    """The Amazon Resource Name (ARN) of the target group."""

    attributes: list[TargetGroupAttribute] = Field(alias="Attributes")
    """The target group attributes."""


class ActionModifyTargetGroupAttributesRequestDict(TypedDict):
    action: Literal["ModifyTargetGroupAttributes"]
    version: Literal["2015-12-01"]
    target_group_arn: str
    attributes: list[TargetGroupAttributeDict]

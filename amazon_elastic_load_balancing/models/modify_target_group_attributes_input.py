from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .target_group_attribute import TargetGroupAttribute, TargetGroupAttributeDict


class ModifyTargetGroupAttributesInput(SdkBaseModel):
    target_group_arn: str = Field(alias="TargetGroupArn")
    """The Amazon Resource Name (ARN) of the target group."""

    attributes: list[TargetGroupAttribute] = Field(alias="Attributes")
    """The target group attributes."""


class ModifyTargetGroupAttributesInputDict(TypedDict):
    target_group_arn: str
    attributes: list[TargetGroupAttributeDict]

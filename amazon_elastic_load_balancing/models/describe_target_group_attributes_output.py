from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .target_group_attribute import TargetGroupAttribute, TargetGroupAttributeDict


class DescribeTargetGroupAttributesOutput(SdkBaseModel):
    attributes: Optional[list[TargetGroupAttribute]] = Field(default=UNSET, alias="Attributes")
    """Information about the target group attributes"""


class DescribeTargetGroupAttributesOutputDict(TypedDict):
    attributes: NotRequired[list[TargetGroupAttributeDict]]

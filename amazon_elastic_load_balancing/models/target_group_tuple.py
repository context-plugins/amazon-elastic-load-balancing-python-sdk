from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TargetGroupTuple(SdkBaseModel):
    target_group_arn: Optional[str] = Field(default=UNSET, alias="TargetGroupArn")
    """The Amazon Resource Name (ARN) of the target group."""

    weight: Optional[int] = Field(default=UNSET, alias="Weight")
    """The weight. The range is 0 to 999."""


class TargetGroupTupleDict(TypedDict):
    target_group_arn: NotRequired[str]
    weight: NotRequired[int]

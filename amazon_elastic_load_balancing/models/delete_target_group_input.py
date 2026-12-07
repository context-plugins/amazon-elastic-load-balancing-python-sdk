from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteTargetGroupInput(SdkBaseModel):
    target_group_arn: str = Field(alias="TargetGroupArn")
    """The Amazon Resource Name (ARN) of the target group."""


class DeleteTargetGroupInputDict(TypedDict):
    target_group_arn: str

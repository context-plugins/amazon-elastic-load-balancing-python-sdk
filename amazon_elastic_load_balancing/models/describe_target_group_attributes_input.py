from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DescribeTargetGroupAttributesInput(SdkBaseModel):
    target_group_arn: str = Field(alias="TargetGroupArn")
    """The Amazon Resource Name (ARN) of the target group."""


class DescribeTargetGroupAttributesInputDict(TypedDict):
    target_group_arn: str

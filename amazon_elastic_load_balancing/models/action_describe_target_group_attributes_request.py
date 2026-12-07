from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionDescribeTargetGroupAttributesRequest(SdkBaseModel):
    action: Literal["DescribeTargetGroupAttributes"] = Field(default="DescribeTargetGroupAttributes", alias="Action")
    version: Literal["2015-12-01"] = Field(default="2015-12-01", alias="Version")
    target_group_arn: str = Field(alias="TargetGroupArn")
    """The Amazon Resource Name (ARN) of the target group."""


class ActionDescribeTargetGroupAttributesRequestDict(TypedDict):
    action: Literal["DescribeTargetGroupAttributes"]
    version: Literal["2015-12-01"]
    target_group_arn: str

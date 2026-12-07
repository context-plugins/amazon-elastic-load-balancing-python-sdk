from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.include import IncludeOrStr
from .target_description import TargetDescription, TargetDescriptionDict


class ActionDescribeTargetHealthRequest(SdkBaseModel):
    action: Literal["DescribeTargetHealth"] = Field(default="DescribeTargetHealth", alias="Action")
    version: Literal["2015-12-01"] = Field(default="2015-12-01", alias="Version")
    target_group_arn: str = Field(alias="TargetGroupArn")
    """The Amazon Resource Name (ARN) of the target group."""

    targets: Optional[list[TargetDescription]] = Field(default=UNSET, alias="Targets")
    """The targets."""

    include: Optional[list[IncludeOrStr]] = Field(default=UNSET, alias="Include")
    """Used to include anomaly detection information."""


class ActionDescribeTargetHealthRequestDict(TypedDict):
    action: Literal["DescribeTargetHealth"]
    version: Literal["2015-12-01"]
    target_group_arn: str
    targets: NotRequired[list[TargetDescriptionDict]]
    include: NotRequired[list[IncludeOrStr]]

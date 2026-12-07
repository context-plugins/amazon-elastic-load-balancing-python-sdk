from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .target_description import TargetDescription, TargetDescriptionDict


class ActionDeregisterTargetsRequest(SdkBaseModel):
    action: Literal["DeregisterTargets"] = Field(default="DeregisterTargets", alias="Action")
    version: Literal["2015-12-01"] = Field(default="2015-12-01", alias="Version")
    target_group_arn: str = Field(alias="TargetGroupArn")
    """The Amazon Resource Name (ARN) of the target group."""

    targets: list[TargetDescription] = Field(alias="Targets")
    """The targets. If you specified a port override when you registered a target, you must specify both the target ID
    and the port when you deregister it."""


class ActionDeregisterTargetsRequestDict(TypedDict):
    action: Literal["DeregisterTargets"]
    version: Literal["2015-12-01"]
    target_group_arn: str
    targets: list[TargetDescriptionDict]

from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionDeleteTargetGroupRequest(SdkBaseModel):
    action: Literal["DeleteTargetGroup"] = Field(default="DeleteTargetGroup", alias="Action")
    version: Literal["2015-12-01"] = Field(default="2015-12-01", alias="Version")
    target_group_arn: str = Field(alias="TargetGroupArn")
    """The Amazon Resource Name (ARN) of the target group."""


class ActionDeleteTargetGroupRequestDict(TypedDict):
    action: Literal["DeleteTargetGroup"]
    version: Literal["2015-12-01"]
    target_group_arn: str

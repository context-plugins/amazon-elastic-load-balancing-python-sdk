from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .target_group_stickiness_config import TargetGroupStickinessConfig, TargetGroupStickinessConfigDict
from .target_group_tuple import TargetGroupTuple, TargetGroupTupleDict


class ForwardActionConfig(SdkBaseModel):
    target_groups: Optional[list[TargetGroupTuple]] = Field(default=UNSET, alias="TargetGroups")
    """The target groups."""

    target_group_stickiness_config: Optional[TargetGroupStickinessConfig] = Field(
        default=UNSET, alias="TargetGroupStickinessConfig"
    )


class ForwardActionConfigDict(TypedDict):
    target_groups: NotRequired[list[TargetGroupTupleDict]]
    target_group_stickiness_config: NotRequired[TargetGroupStickinessConfigDict]

from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .target_group import TargetGroup, TargetGroupDict


class DescribeTargetGroupsOutput(SdkBaseModel):
    target_groups: Optional[list[TargetGroup]] = Field(default=UNSET, alias="TargetGroups")
    """Information about the target groups."""

    next_marker: Optional[str] = Field(default=UNSET, alias="NextMarker")
    """If there are additional results, this is the marker for the next set of results. Otherwise, this is null."""


class DescribeTargetGroupsOutputDict(TypedDict):
    target_groups: NotRequired[list[TargetGroupDict]]
    next_marker: NotRequired[str]

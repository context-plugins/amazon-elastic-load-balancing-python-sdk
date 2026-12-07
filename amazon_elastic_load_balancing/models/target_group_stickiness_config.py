from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TargetGroupStickinessConfig(SdkBaseModel):
    enabled: Optional[bool] = Field(default=UNSET, alias="Enabled")
    """Indicates whether target group stickiness is enabled."""

    duration_seconds: Optional[int] = Field(default=UNSET, alias="DurationSeconds")
    """[Application Load Balancers] The time period, in seconds, during which requests from a client should be routed to
    the same target group. The range is 1-604800 seconds (7 days). You must specify this value when enabling target
    group stickiness."""


class TargetGroupStickinessConfigDict(TypedDict):
    enabled: NotRequired[bool]
    duration_seconds: NotRequired[int]

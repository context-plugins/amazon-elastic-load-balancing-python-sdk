from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.reason_target_health import ReasonTargetHealthOrStr
from .enums.state_target_health import StateTargetHealthOrStr


class TargetHealth(SdkBaseModel):
    state: Optional[StateTargetHealthOrStr] = Field(default=UNSET, alias="State")
    """The state of the target."""

    reason: Optional[ReasonTargetHealthOrStr] = Field(default=UNSET, alias="Reason")
    """The reason code. If the target state is healthy, a reason code is not provided. If the target state is initial,
    the reason code can be one of the following values: Elb.RegistrationInProgress - The target is in the process of
    being registered with the load balancer. Elb.InitialHealthChecking - The load balancer is still sending the target
    the minimum number of health checks required to determine its health status. If the target state is unhealthy, the
    reason code can be one of the following values: Target.ResponseCodeMismatch - The health checks did not return an
    expected HTTP code. Target.Time"""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of the target health that provides additional details. If the state is healthy, a description is
    not provided."""


class TargetHealthDict(TypedDict):
    state: NotRequired[StateTargetHealthOrStr]
    reason: NotRequired[ReasonTargetHealthOrStr]
    description: NotRequired[str]

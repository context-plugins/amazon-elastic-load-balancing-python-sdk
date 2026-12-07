from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.code import CodeOrStr


class LoadBalancerState(SdkBaseModel):
    code: Optional[CodeOrStr] = Field(default=UNSET, alias="Code")
    """The state code. The initial state of the load balancer is provisioning. After the load balancer is fully set up
    and ready to route traffic, its state is active. If load balancer is routing traffic but does not have the resources
    it needs to scale, its state isactive_impaired. If the load balancer could not be set up, its state is failed."""

    reason: Optional[str] = Field(default=UNSET, alias="Reason")
    """A description of the state."""


class LoadBalancerStateDict(TypedDict):
    code: NotRequired[CodeOrStr]
    reason: NotRequired[str]

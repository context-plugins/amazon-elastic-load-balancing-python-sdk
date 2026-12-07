from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ApplySecurityGroupsToLoadBalancerOutput(SdkBaseModel):
    security_groups: Optional[list[str]] = Field(default=UNSET, alias="SecurityGroups")
    """The IDs of the security groups associated with the load balancer."""


class ApplySecurityGroupsToLoadBalancerOutputDict(TypedDict):
    security_groups: NotRequired[list[str]]

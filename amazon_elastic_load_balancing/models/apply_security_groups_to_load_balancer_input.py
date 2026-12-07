from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ApplySecurityGroupsToLoadBalancerInput(SdkBaseModel):
    load_balancer_name: str = Field(alias="LoadBalancerName")
    """The name of the load balancer."""

    security_groups: list[str] = Field(alias="SecurityGroups")
    """The IDs of the security groups to associate with the load balancer. Note that you cannot specify the name of the
    security group."""


class ApplySecurityGroupsToLoadBalancerInputDict(TypedDict):
    load_balancer_name: str
    security_groups: list[str]

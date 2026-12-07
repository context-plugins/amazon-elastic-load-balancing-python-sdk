from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionApplySecurityGroupsToLoadBalancerRequest(SdkBaseModel):
    action: Literal["ApplySecurityGroupsToLoadBalancer"] = Field(
        default="ApplySecurityGroupsToLoadBalancer", alias="Action"
    )
    version: Literal["2012-06-01"] = Field(default="2012-06-01", alias="Version")
    load_balancer_name: str = Field(alias="LoadBalancerName")
    """The name of the load balancer."""

    security_groups: list[str] = Field(alias="SecurityGroups")
    """The IDs of the security groups to associate with the load balancer. Note that you cannot specify the name of the
    security group."""


class ActionApplySecurityGroupsToLoadBalancerRequestDict(TypedDict):
    action: Literal["ApplySecurityGroupsToLoadBalancer"]
    version: Literal["2012-06-01"]
    load_balancer_name: str
    security_groups: list[str]

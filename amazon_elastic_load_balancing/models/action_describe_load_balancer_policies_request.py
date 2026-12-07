from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionDescribeLoadBalancerPoliciesRequest(SdkBaseModel):
    action: Literal["DescribeLoadBalancerPolicies"] = Field(default="DescribeLoadBalancerPolicies", alias="Action")
    version: Literal["2012-06-01"] = Field(default="2012-06-01", alias="Version")
    load_balancer_name: Optional[str] = Field(default=UNSET, alias="LoadBalancerName")
    """The name of the load balancer."""

    policy_names: Optional[list[str]] = Field(default=UNSET, alias="PolicyNames")
    """The names of the policies."""


class ActionDescribeLoadBalancerPoliciesRequestDict(TypedDict):
    action: Literal["DescribeLoadBalancerPolicies"]
    version: Literal["2012-06-01"]
    load_balancer_name: NotRequired[str]
    policy_names: NotRequired[list[str]]

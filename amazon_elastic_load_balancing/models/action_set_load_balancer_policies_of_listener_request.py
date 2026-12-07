from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionSetLoadBalancerPoliciesOfListenerRequest(SdkBaseModel):
    action: Literal["SetLoadBalancerPoliciesOfListener"] = Field(
        default="SetLoadBalancerPoliciesOfListener", alias="Action"
    )
    version: Literal["2012-06-01"] = Field(default="2012-06-01", alias="Version")
    load_balancer_name: str = Field(alias="LoadBalancerName")
    """The name of the load balancer."""

    load_balancer_port: int = Field(alias="LoadBalancerPort")
    """The external port of the load balancer."""

    policy_names: list[str] = Field(alias="PolicyNames")
    """The names of the policies. This list must include all policies to be enabled. If you omit a policy that is
    currently enabled, it is disabled. If the list is empty, all current policies are disabled."""


class ActionSetLoadBalancerPoliciesOfListenerRequestDict(TypedDict):
    action: Literal["SetLoadBalancerPoliciesOfListener"]
    version: Literal["2012-06-01"]
    load_balancer_name: str
    load_balancer_port: int
    policy_names: list[str]

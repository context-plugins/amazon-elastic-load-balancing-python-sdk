from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class SetLoadBalancerPoliciesOfListenerInput(SdkBaseModel):
    load_balancer_name: str = Field(alias="LoadBalancerName")
    """The name of the load balancer."""

    load_balancer_port: int = Field(alias="LoadBalancerPort")
    """The external port of the load balancer."""

    policy_names: list[str] = Field(alias="PolicyNames")
    """The names of the policies. This list must include all policies to be enabled. If you omit a policy that is
    currently enabled, it is disabled. If the list is empty, all current policies are disabled."""


class SetLoadBalancerPoliciesOfListenerInputDict(TypedDict):
    load_balancer_name: str
    load_balancer_port: int
    policy_names: list[str]

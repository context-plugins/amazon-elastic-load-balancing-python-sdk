from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionSetLoadBalancerPoliciesForBackendServerRequest(SdkBaseModel):
    action: Literal["SetLoadBalancerPoliciesForBackendServer"] = Field(
        default="SetLoadBalancerPoliciesForBackendServer", alias="Action"
    )
    version: Literal["2012-06-01"] = Field(default="2012-06-01", alias="Version")
    load_balancer_name: str = Field(alias="LoadBalancerName")
    """The name of the load balancer."""

    instance_port: int = Field(alias="InstancePort")
    """The port number associated with the EC2 instance."""

    policy_names: list[str] = Field(alias="PolicyNames")
    """The names of the policies. If the list is empty, then all current polices are removed from the EC2 instance."""


class ActionSetLoadBalancerPoliciesForBackendServerRequestDict(TypedDict):
    action: Literal["SetLoadBalancerPoliciesForBackendServer"]
    version: Literal["2012-06-01"]
    load_balancer_name: str
    instance_port: int
    policy_names: list[str]

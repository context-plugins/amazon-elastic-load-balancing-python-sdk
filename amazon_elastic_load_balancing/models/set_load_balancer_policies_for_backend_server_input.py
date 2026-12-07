from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class SetLoadBalancerPoliciesForBackendServerInput(SdkBaseModel):
    load_balancer_name: str = Field(alias="LoadBalancerName")
    """The name of the load balancer."""

    instance_port: int = Field(alias="InstancePort")
    """The port number associated with the EC2 instance."""

    policy_names: list[str] = Field(alias="PolicyNames")
    """The names of the policies. If the list is empty, then all current polices are removed from the EC2 instance."""


class SetLoadBalancerPoliciesForBackendServerInputDict(TypedDict):
    load_balancer_name: str
    instance_port: int
    policy_names: list[str]

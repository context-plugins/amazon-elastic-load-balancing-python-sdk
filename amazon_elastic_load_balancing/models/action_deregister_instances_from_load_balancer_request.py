from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .instance import Instance, InstanceDict


class ActionDeregisterInstancesFromLoadBalancerRequest(SdkBaseModel):
    action: Literal["DeregisterInstancesFromLoadBalancer"] = Field(
        default="DeregisterInstancesFromLoadBalancer", alias="Action"
    )
    version: Literal["2012-06-01"] = Field(default="2012-06-01", alias="Version")
    load_balancer_name: str = Field(alias="LoadBalancerName")
    """The name of the load balancer."""

    instances: list[Instance] = Field(alias="Instances")
    """The IDs of the instances."""


class ActionDeregisterInstancesFromLoadBalancerRequestDict(TypedDict):
    action: Literal["DeregisterInstancesFromLoadBalancer"]
    version: Literal["2012-06-01"]
    load_balancer_name: str
    instances: list[InstanceDict]

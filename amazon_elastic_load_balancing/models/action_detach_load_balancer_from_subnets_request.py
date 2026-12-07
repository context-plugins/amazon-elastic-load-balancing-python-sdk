from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionDetachLoadBalancerFromSubnetsRequest(SdkBaseModel):
    action: Literal["DetachLoadBalancerFromSubnets"] = Field(default="DetachLoadBalancerFromSubnets", alias="Action")
    version: Literal["2012-06-01"] = Field(default="2012-06-01", alias="Version")
    load_balancer_name: str = Field(alias="LoadBalancerName")
    """The name of the load balancer."""

    subnets: list[str] = Field(alias="Subnets")
    """The IDs of the subnets."""


class ActionDetachLoadBalancerFromSubnetsRequestDict(TypedDict):
    action: Literal["DetachLoadBalancerFromSubnets"]
    version: Literal["2012-06-01"]
    load_balancer_name: str
    subnets: list[str]

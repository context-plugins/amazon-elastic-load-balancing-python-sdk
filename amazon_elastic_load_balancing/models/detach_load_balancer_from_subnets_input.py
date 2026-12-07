from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DetachLoadBalancerFromSubnetsInput(SdkBaseModel):
    load_balancer_name: str = Field(alias="LoadBalancerName")
    """The name of the load balancer."""

    subnets: list[str] = Field(alias="Subnets")
    """The IDs of the subnets."""


class DetachLoadBalancerFromSubnetsInputDict(TypedDict):
    load_balancer_name: str
    subnets: list[str]

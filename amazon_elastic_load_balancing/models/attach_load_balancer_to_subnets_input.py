from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AttachLoadBalancerToSubnetsInput(SdkBaseModel):
    load_balancer_name: str = Field(alias="LoadBalancerName")
    """The name of the load balancer."""

    subnets: list[str] = Field(alias="Subnets")
    """The IDs of the subnets to add. You can add only one subnet per Availability Zone."""


class AttachLoadBalancerToSubnetsInputDict(TypedDict):
    load_balancer_name: str
    subnets: list[str]

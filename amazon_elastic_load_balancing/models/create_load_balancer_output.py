from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .load_balancer import LoadBalancer, LoadBalancerDict


class CreateLoadBalancerOutput(SdkBaseModel):
    load_balancers: Optional[list[LoadBalancer]] = Field(default=UNSET, alias="LoadBalancers")
    """Information about the load balancer."""


class CreateLoadBalancerOutputDict(TypedDict):
    load_balancers: NotRequired[list[LoadBalancerDict]]

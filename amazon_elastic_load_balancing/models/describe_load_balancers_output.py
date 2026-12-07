from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .load_balancer import LoadBalancer, LoadBalancerDict


class DescribeLoadBalancersOutput(SdkBaseModel):
    load_balancers: Optional[list[LoadBalancer]] = Field(default=UNSET, alias="LoadBalancers")
    """Information about the load balancers."""

    next_marker: Optional[str] = Field(default=UNSET, alias="NextMarker")
    """If there are additional results, this is the marker for the next set of results. Otherwise, this is null."""


class DescribeLoadBalancersOutputDict(TypedDict):
    load_balancers: NotRequired[list[LoadBalancerDict]]
    next_marker: NotRequired[str]

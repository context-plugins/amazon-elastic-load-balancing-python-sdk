from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .elasticloadbalancing_listener import ElasticloadbalancingListener, ElasticloadbalancingListenerDict


class CreateLoadBalancerListenerInput(SdkBaseModel):
    load_balancer_name: str = Field(alias="LoadBalancerName")
    """The name of the load balancer."""

    listeners: list[ElasticloadbalancingListener] = Field(alias="Listeners")
    """The listeners."""


class CreateLoadBalancerListenerInputDict(TypedDict):
    load_balancer_name: str
    listeners: list[ElasticloadbalancingListenerDict]

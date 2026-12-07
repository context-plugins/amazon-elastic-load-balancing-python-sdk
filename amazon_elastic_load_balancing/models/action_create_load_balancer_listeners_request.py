from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .elasticloadbalancing_listener import ElasticloadbalancingListener, ElasticloadbalancingListenerDict


class ActionCreateLoadBalancerListenersRequest(SdkBaseModel):
    action: Literal["CreateLoadBalancerListeners"] = Field(default="CreateLoadBalancerListeners", alias="Action")
    version: Literal["2012-06-01"] = Field(default="2012-06-01", alias="Version")
    load_balancer_name: str = Field(alias="LoadBalancerName")
    """The name of the load balancer."""

    listeners: list[ElasticloadbalancingListener] = Field(alias="Listeners")
    """The listeners."""


class ActionCreateLoadBalancerListenersRequestDict(TypedDict):
    action: Literal["CreateLoadBalancerListeners"]
    version: Literal["2012-06-01"]
    load_balancer_name: str
    listeners: list[ElasticloadbalancingListenerDict]

from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionDeleteLoadBalancerListenersRequest(SdkBaseModel):
    action: Literal["DeleteLoadBalancerListeners"] = Field(default="DeleteLoadBalancerListeners", alias="Action")
    version: Literal["2012-06-01"] = Field(default="2012-06-01", alias="Version")
    load_balancer_name: str = Field(alias="LoadBalancerName")
    """The name of the load balancer."""

    load_balancer_ports: list[int] = Field(alias="LoadBalancerPorts")
    """The client port numbers of the listeners."""


class ActionDeleteLoadBalancerListenersRequestDict(TypedDict):
    action: Literal["DeleteLoadBalancerListeners"]
    version: Literal["2012-06-01"]
    load_balancer_name: str
    load_balancer_ports: list[int]

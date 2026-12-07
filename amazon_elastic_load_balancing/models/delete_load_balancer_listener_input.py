from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteLoadBalancerListenerInput(SdkBaseModel):
    load_balancer_name: str = Field(alias="LoadBalancerName")
    """The name of the load balancer."""

    load_balancer_ports: list[int] = Field(alias="LoadBalancerPorts")
    """The client port numbers of the listeners."""


class DeleteLoadBalancerListenerInputDict(TypedDict):
    load_balancer_name: str
    load_balancer_ports: list[int]

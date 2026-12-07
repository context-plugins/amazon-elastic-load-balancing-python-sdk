from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .instance import Instance, InstanceDict


class DeregisterEndPointsInput(SdkBaseModel):
    load_balancer_name: str = Field(alias="LoadBalancerName")
    """The name of the load balancer."""

    instances: list[Instance] = Field(alias="Instances")
    """The IDs of the instances."""


class DeregisterEndPointsInputDict(TypedDict):
    load_balancer_name: str
    instances: list[InstanceDict]

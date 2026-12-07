from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .instance import Instance, InstanceDict


class DescribeEndPointStateInput(SdkBaseModel):
    load_balancer_name: str = Field(alias="LoadBalancerName")
    """The name of the load balancer."""

    instances: Optional[list[Instance]] = Field(default=UNSET, alias="Instances")
    """The IDs of the instances."""


class DescribeEndPointStateInputDict(TypedDict):
    load_balancer_name: str
    instances: NotRequired[list[InstanceDict]]

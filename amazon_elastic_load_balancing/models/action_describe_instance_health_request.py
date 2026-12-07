from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .instance import Instance, InstanceDict


class ActionDescribeInstanceHealthRequest(SdkBaseModel):
    action: Literal["DescribeInstanceHealth"] = Field(default="DescribeInstanceHealth", alias="Action")
    version: Literal["2012-06-01"] = Field(default="2012-06-01", alias="Version")
    load_balancer_name: str = Field(alias="LoadBalancerName")
    """The name of the load balancer."""

    instances: Optional[list[Instance]] = Field(default=UNSET, alias="Instances")
    """The IDs of the instances."""


class ActionDescribeInstanceHealthRequestDict(TypedDict):
    action: Literal["DescribeInstanceHealth"]
    version: Literal["2012-06-01"]
    load_balancer_name: str
    instances: NotRequired[list[InstanceDict]]

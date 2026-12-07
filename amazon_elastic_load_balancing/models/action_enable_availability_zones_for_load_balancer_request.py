from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionEnableAvailabilityZonesForLoadBalancerRequest(SdkBaseModel):
    action: Literal["EnableAvailabilityZonesForLoadBalancer"] = Field(
        default="EnableAvailabilityZonesForLoadBalancer", alias="Action"
    )
    version: Literal["2012-06-01"] = Field(default="2012-06-01", alias="Version")
    load_balancer_name: str = Field(alias="LoadBalancerName")
    """The name of the load balancer."""

    availability_zones: list[str] = Field(alias="AvailabilityZones")
    """The Availability Zones. These must be in the same region as the load balancer."""


class ActionEnableAvailabilityZonesForLoadBalancerRequestDict(TypedDict):
    action: Literal["EnableAvailabilityZonesForLoadBalancer"]
    version: Literal["2012-06-01"]
    load_balancer_name: str
    availability_zones: list[str]

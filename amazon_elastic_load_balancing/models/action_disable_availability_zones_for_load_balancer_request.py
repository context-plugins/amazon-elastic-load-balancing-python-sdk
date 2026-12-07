from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionDisableAvailabilityZonesForLoadBalancerRequest(SdkBaseModel):
    action: Literal["DisableAvailabilityZonesForLoadBalancer"] = Field(
        default="DisableAvailabilityZonesForLoadBalancer", alias="Action"
    )
    version: Literal["2012-06-01"] = Field(default="2012-06-01", alias="Version")
    load_balancer_name: str = Field(alias="LoadBalancerName")
    """The name of the load balancer."""

    availability_zones: list[str] = Field(alias="AvailabilityZones")
    """The Availability Zones."""


class ActionDisableAvailabilityZonesForLoadBalancerRequestDict(TypedDict):
    action: Literal["DisableAvailabilityZonesForLoadBalancer"]
    version: Literal["2012-06-01"]
    load_balancer_name: str
    availability_zones: list[str]

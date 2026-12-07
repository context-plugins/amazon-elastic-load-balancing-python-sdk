from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AddAvailabilityZonesInput(SdkBaseModel):
    load_balancer_name: str = Field(alias="LoadBalancerName")
    """The name of the load balancer."""

    availability_zones: list[str] = Field(alias="AvailabilityZones")
    """The Availability Zones. These must be in the same region as the load balancer."""


class AddAvailabilityZonesInputDict(TypedDict):
    load_balancer_name: str
    availability_zones: list[str]

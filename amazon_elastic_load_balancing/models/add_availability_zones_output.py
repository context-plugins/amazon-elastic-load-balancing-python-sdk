from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AddAvailabilityZonesOutput(SdkBaseModel):
    availability_zones: Optional[list[str]] = Field(default=UNSET, alias="AvailabilityZones")
    """The updated list of Availability Zones for the load balancer."""


class AddAvailabilityZonesOutputDict(TypedDict):
    availability_zones: NotRequired[list[str]]

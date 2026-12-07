from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .capacity_reservation_status import CapacityReservationStatus, CapacityReservationStatusDict


class ZonalCapacityReservationState(SdkBaseModel):
    state: Optional[CapacityReservationStatus] = Field(default=UNSET, alias="State")
    availability_zone: Optional[str] = Field(default=UNSET, alias="AvailabilityZone")
    """Information about the Availability Zone."""

    effective_capacity_units: Optional[float] = Field(default=UNSET, alias="EffectiveCapacityUnits")
    """The number of effective capacity units."""


class ZonalCapacityReservationStateDict(TypedDict):
    state: NotRequired[CapacityReservationStatusDict]
    availability_zone: NotRequired[str]
    effective_capacity_units: NotRequired[float]

from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .minimum_load_balancer_capacity import MinimumLoadBalancerCapacity, MinimumLoadBalancerCapacityDict
from .zonal_capacity_reservation_state import ZonalCapacityReservationState, ZonalCapacityReservationStateDict


class DescribeCapacityReservationOutput(SdkBaseModel):
    last_modified_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastModifiedTime")
    """The last time the capacity reservation was modified."""

    decrease_requests_remaining: Optional[int] = Field(default=UNSET, alias="DecreaseRequestsRemaining")
    """The amount of daily capacity decreases remaining."""

    minimum_load_balancer_capacity: Optional[MinimumLoadBalancerCapacity] = Field(
        default=UNSET, alias="MinimumLoadBalancerCapacity"
    )
    capacity_reservation_state: Optional[list[ZonalCapacityReservationState]] = Field(
        default=UNSET, alias="CapacityReservationState"
    )
    """The state of the capacity reservation."""


class DescribeCapacityReservationOutputDict(TypedDict):
    last_modified_time: NotRequired[RFC3339DateTime]
    decrease_requests_remaining: NotRequired[int]
    minimum_load_balancer_capacity: NotRequired[MinimumLoadBalancerCapacityDict]
    capacity_reservation_state: NotRequired[list[ZonalCapacityReservationStateDict]]

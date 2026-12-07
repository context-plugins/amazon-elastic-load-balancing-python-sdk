from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .minimum_load_balancer_capacity import MinimumLoadBalancerCapacity, MinimumLoadBalancerCapacityDict


class ModifyCapacityReservationInput(SdkBaseModel):
    load_balancer_arn: str = Field(alias="LoadBalancerArn")
    """The Amazon Resource Name (ARN) of the load balancer."""

    minimum_load_balancer_capacity: Optional[MinimumLoadBalancerCapacity] = Field(
        default=UNSET, alias="MinimumLoadBalancerCapacity"
    )
    reset_capacity_reservation: Optional[bool] = Field(default=UNSET, alias="ResetCapacityReservation")
    """Resets the capacity reservation."""


class ModifyCapacityReservationInputDict(TypedDict):
    load_balancer_arn: str
    minimum_load_balancer_capacity: NotRequired[MinimumLoadBalancerCapacityDict]
    reset_capacity_reservation: NotRequired[bool]

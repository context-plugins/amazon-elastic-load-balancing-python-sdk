from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class MinimumLoadBalancerCapacity(SdkBaseModel):
    capacity_units: Optional[int] = Field(default=UNSET, alias="CapacityUnits")
    """The number of capacity units."""


class MinimumLoadBalancerCapacityDict(TypedDict):
    capacity_units: NotRequired[int]

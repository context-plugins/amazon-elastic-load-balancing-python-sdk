from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.code_elastic_load_balancing_operations_api import CodeElasticLoadBalancingOperationsApiOrStr


class CapacityReservationStatus(SdkBaseModel):
    code: Optional[CodeElasticLoadBalancingOperationsApiOrStr] = Field(default=UNSET, alias="Code")
    """The status code."""

    reason: Optional[str] = Field(default=UNSET, alias="Reason")
    """The reason code for the status."""


class CapacityReservationStatusDict(TypedDict):
    code: NotRequired[CodeElasticLoadBalancingOperationsApiOrStr]
    reason: NotRequired[str]

from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DetachLoadBalancerFromSubnetsOutput(SdkBaseModel):
    subnets: Optional[list[str]] = Field(default=UNSET, alias="Subnets")
    """The IDs of the remaining subnets for the load balancer."""


class DetachLoadBalancerFromSubnetsOutputDict(TypedDict):
    subnets: NotRequired[list[str]]

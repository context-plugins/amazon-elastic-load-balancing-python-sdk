from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AttachLoadBalancerToSubnetsOutput(SdkBaseModel):
    subnets: Optional[list[str]] = Field(default=UNSET, alias="Subnets")
    """The IDs of the subnets attached to the load balancer."""


class AttachLoadBalancerToSubnetsOutputDict(TypedDict):
    subnets: NotRequired[list[str]]

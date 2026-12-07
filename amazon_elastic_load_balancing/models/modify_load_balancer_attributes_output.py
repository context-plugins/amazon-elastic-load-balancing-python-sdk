from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .load_balancer_attribute import LoadBalancerAttribute, LoadBalancerAttributeDict


class ModifyLoadBalancerAttributesOutput(SdkBaseModel):
    attributes: Optional[list[LoadBalancerAttribute]] = Field(default=UNSET, alias="Attributes")
    """Information about the load balancer attributes."""


class ModifyLoadBalancerAttributesOutputDict(TypedDict):
    attributes: NotRequired[list[LoadBalancerAttributeDict]]

from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .load_balancer_attribute import LoadBalancerAttribute, LoadBalancerAttributeDict


class ModifyLoadBalancerAttributesInput(SdkBaseModel):
    load_balancer_arn: str = Field(alias="LoadBalancerArn")
    """The Amazon Resource Name (ARN) of the load balancer."""

    attributes: list[LoadBalancerAttribute] = Field(alias="Attributes")
    """The load balancer attributes."""


class ModifyLoadBalancerAttributesInputDict(TypedDict):
    load_balancer_arn: str
    attributes: list[LoadBalancerAttributeDict]

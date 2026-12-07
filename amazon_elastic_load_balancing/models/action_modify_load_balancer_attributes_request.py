from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .load_balancer_attribute import LoadBalancerAttribute, LoadBalancerAttributeDict


class ActionModifyLoadBalancerAttributesRequest(SdkBaseModel):
    action: Literal["ModifyLoadBalancerAttributes"] = Field(default="ModifyLoadBalancerAttributes", alias="Action")
    version: Literal["2015-12-01"] = Field(default="2015-12-01", alias="Version")
    load_balancer_arn: str = Field(alias="LoadBalancerArn")
    """The Amazon Resource Name (ARN) of the load balancer."""

    attributes: list[LoadBalancerAttribute] = Field(alias="Attributes")
    """The load balancer attributes."""


class ActionModifyLoadBalancerAttributesRequestDict(TypedDict):
    action: Literal["ModifyLoadBalancerAttributes"]
    version: Literal["2015-12-01"]
    load_balancer_arn: str
    attributes: list[LoadBalancerAttributeDict]

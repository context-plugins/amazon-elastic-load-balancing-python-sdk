from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .policy_attribute import PolicyAttribute, PolicyAttributeDict


class ActionCreateLoadBalancerPolicyRequest(SdkBaseModel):
    action: Literal["CreateLoadBalancerPolicy"] = Field(default="CreateLoadBalancerPolicy", alias="Action")
    version: Literal["2012-06-01"] = Field(default="2012-06-01", alias="Version")
    load_balancer_name: str = Field(alias="LoadBalancerName")
    """The name of the load balancer."""

    policy_name: str = Field(alias="PolicyName")
    """The name of the load balancer policy to be created. This name must be unique within the set of policies for this
    load balancer."""

    policy_type_name: str = Field(alias="PolicyTypeName")
    """The name of the base policy type. To get the list of policy types, use DescribeLoadBalancerPolicyTypes."""

    policy_attributes: Optional[list[PolicyAttribute]] = Field(default=UNSET, alias="PolicyAttributes")
    """The policy attributes."""


class ActionCreateLoadBalancerPolicyRequestDict(TypedDict):
    action: Literal["CreateLoadBalancerPolicy"]
    version: Literal["2012-06-01"]
    load_balancer_name: str
    policy_name: str
    policy_type_name: str
    policy_attributes: NotRequired[list[PolicyAttributeDict]]

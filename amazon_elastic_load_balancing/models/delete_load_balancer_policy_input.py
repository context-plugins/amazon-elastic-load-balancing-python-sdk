from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteLoadBalancerPolicyInput(SdkBaseModel):
    load_balancer_name: str = Field(alias="LoadBalancerName")
    """The name of the load balancer."""

    policy_name: str = Field(alias="PolicyName")
    """The name of the policy."""


class DeleteLoadBalancerPolicyInputDict(TypedDict):
    load_balancer_name: str
    policy_name: str

from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeLoadBalancerPoliciesInput(SdkBaseModel):
    load_balancer_name: Optional[str] = Field(default=UNSET, alias="LoadBalancerName")
    """The name of the load balancer."""

    policy_names: Optional[list[str]] = Field(default=UNSET, alias="PolicyNames")
    """The names of the policies."""


class DescribeLoadBalancerPoliciesInputDict(TypedDict):
    load_balancer_name: NotRequired[str]
    policy_names: NotRequired[list[str]]

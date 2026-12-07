from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionDeleteLoadBalancerPolicyRequest(SdkBaseModel):
    action: Literal["DeleteLoadBalancerPolicy"] = Field(default="DeleteLoadBalancerPolicy", alias="Action")
    version: Literal["2012-06-01"] = Field(default="2012-06-01", alias="Version")
    load_balancer_name: str = Field(alias="LoadBalancerName")
    """The name of the load balancer."""

    policy_name: str = Field(alias="PolicyName")
    """The name of the policy."""


class ActionDeleteLoadBalancerPolicyRequestDict(TypedDict):
    action: Literal["DeleteLoadBalancerPolicy"]
    version: Literal["2012-06-01"]
    load_balancer_name: str
    policy_name: str

from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionDescribeLoadBalancerPolicyTypesRequest(SdkBaseModel):
    action: Literal["DescribeLoadBalancerPolicyTypes"] = Field(
        default="DescribeLoadBalancerPolicyTypes", alias="Action"
    )
    version: Literal["2012-06-01"] = Field(default="2012-06-01", alias="Version")
    policy_type_names: Optional[list[str]] = Field(default=UNSET, alias="PolicyTypeNames")
    """The names of the policy types. If no names are specified, describes all policy types defined by Elastic Load
    Balancing."""


class ActionDescribeLoadBalancerPolicyTypesRequestDict(TypedDict):
    action: Literal["DescribeLoadBalancerPolicyTypes"]
    version: Literal["2012-06-01"]
    policy_type_names: NotRequired[list[str]]

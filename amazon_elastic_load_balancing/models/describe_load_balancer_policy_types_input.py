from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeLoadBalancerPolicyTypesInput(SdkBaseModel):
    policy_type_names: Optional[list[str]] = Field(default=UNSET, alias="PolicyTypeNames")
    """The names of the policy types. If no names are specified, describes all policy types defined by Elastic Load
    Balancing."""


class DescribeLoadBalancerPolicyTypesInputDict(TypedDict):
    policy_type_names: NotRequired[list[str]]

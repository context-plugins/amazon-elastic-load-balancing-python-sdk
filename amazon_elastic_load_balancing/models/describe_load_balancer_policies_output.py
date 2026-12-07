from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .policy_description import PolicyDescription, PolicyDescriptionDict


class DescribeLoadBalancerPoliciesOutput(SdkBaseModel):
    policy_descriptions: Optional[list[PolicyDescription]] = Field(default=UNSET, alias="PolicyDescriptions")
    """Information about the policies."""


class DescribeLoadBalancerPoliciesOutputDict(TypedDict):
    policy_descriptions: NotRequired[list[PolicyDescriptionDict]]

from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .policy_type_description import PolicyTypeDescription, PolicyTypeDescriptionDict


class DescribeLoadBalancerPolicyTypesOutput(SdkBaseModel):
    policy_type_descriptions: Optional[list[PolicyTypeDescription]] = Field(
        default=UNSET, alias="PolicyTypeDescriptions"
    )
    """Information about the policy types."""


class DescribeLoadBalancerPolicyTypesOutputDict(TypedDict):
    policy_type_descriptions: NotRequired[list[PolicyTypeDescriptionDict]]

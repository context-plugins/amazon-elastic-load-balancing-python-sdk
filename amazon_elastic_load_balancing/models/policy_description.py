from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .policy_attribute_description import PolicyAttributeDescription, PolicyAttributeDescriptionDict


class PolicyDescription(SdkBaseModel):
    policy_name: Optional[str] = Field(default=UNSET, alias="PolicyName")
    """The name of the policy."""

    policy_type_name: Optional[str] = Field(default=UNSET, alias="PolicyTypeName")
    """The name of the policy type."""

    policy_attribute_descriptions: Optional[list[PolicyAttributeDescription]] = Field(
        default=UNSET, alias="PolicyAttributeDescriptions"
    )
    """The policy attributes."""


class PolicyDescriptionDict(TypedDict):
    policy_name: NotRequired[str]
    policy_type_name: NotRequired[str]
    policy_attribute_descriptions: NotRequired[list[PolicyAttributeDescriptionDict]]

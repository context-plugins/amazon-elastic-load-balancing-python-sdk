from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .policy_attribute_type_description import PolicyAttributeTypeDescription, PolicyAttributeTypeDescriptionDict


class PolicyTypeDescription(SdkBaseModel):
    policy_type_name: Optional[str] = Field(default=UNSET, alias="PolicyTypeName")
    """The name of the policy type."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of the policy type."""

    policy_attribute_type_descriptions: Optional[list[PolicyAttributeTypeDescription]] = Field(
        default=UNSET, alias="PolicyAttributeTypeDescriptions"
    )
    """The description of the policy attributes associated with the policies defined by Elastic Load Balancing."""


class PolicyTypeDescriptionDict(TypedDict):
    policy_type_name: NotRequired[str]
    description: NotRequired[str]
    policy_attribute_type_descriptions: NotRequired[list[PolicyAttributeTypeDescriptionDict]]

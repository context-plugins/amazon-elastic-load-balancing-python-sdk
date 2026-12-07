from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PolicyAttributeTypeDescription(SdkBaseModel):
    attribute_name: Optional[str] = Field(default=UNSET, alias="AttributeName")
    """The name of the attribute."""

    attribute_type: Optional[str] = Field(default=UNSET, alias="AttributeType")
    """The type of the attribute. For example, Boolean or Integer."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of the attribute."""

    default_value: Optional[str] = Field(default=UNSET, alias="DefaultValue")
    """The default value of the attribute, if applicable."""

    cardinality: Optional[str] = Field(default=UNSET, alias="Cardinality")
    """The cardinality of the attribute. Valid values: ONE(1) : Single value required ZERO_OR_ONE(0..1) : Up to one
    value is allowed ZERO_OR_MORE(0..*) : Optional. Multiple values are allowed ONE_OR_MORE(1..*0) : Required. Multiple
    values are allowed"""


class PolicyAttributeTypeDescriptionDict(TypedDict):
    attribute_name: NotRequired[str]
    attribute_type: NotRequired[str]
    description: NotRequired[str]
    default_value: NotRequired[str]
    cardinality: NotRequired[str]

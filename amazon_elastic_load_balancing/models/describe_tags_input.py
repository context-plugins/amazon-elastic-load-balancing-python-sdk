from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DescribeTagsInput(SdkBaseModel):
    resource_arns: list[str] = Field(alias="ResourceArns")
    """The Amazon Resource Names (ARN) of the resources. You can specify up to 20 resources in a single call."""


class DescribeTagsInputDict(TypedDict):
    resource_arns: list[str]

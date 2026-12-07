from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class RemoveTagsInput(SdkBaseModel):
    resource_arns: list[str] = Field(alias="ResourceArns")
    """The Amazon Resource Name (ARN) of the resource."""

    tag_keys: list[str] = Field(alias="TagKeys")
    """The tag keys for the tags to remove."""


class RemoveTagsInputDict(TypedDict):
    resource_arns: list[str]
    tag_keys: list[str]

from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .tag_model import TagModel, TagModelDict


class AddTagsInput(SdkBaseModel):
    resource_arns: list[str] = Field(alias="ResourceArns")
    """The Amazon Resource Name (ARN) of the resource."""

    tags: list[TagModel] = Field(alias="Tags")
    """The tags."""


class AddTagsInputDict(TypedDict):
    resource_arns: list[str]
    tags: list[TagModelDict]

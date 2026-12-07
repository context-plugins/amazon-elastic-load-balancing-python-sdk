from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_description import TagDescription, TagDescriptionDict


class DescribeTagsOutput(SdkBaseModel):
    tag_descriptions: Optional[list[TagDescription]] = Field(default=UNSET, alias="TagDescriptions")
    """Information about the tags."""


class DescribeTagsOutputDict(TypedDict):
    tag_descriptions: NotRequired[list[TagDescriptionDict]]

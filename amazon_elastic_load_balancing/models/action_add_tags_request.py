from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .tag_model import TagModel, TagModelDict


class ActionAddTagsRequest(SdkBaseModel):
    action: Literal["AddTags"] = Field(default="AddTags", alias="Action")
    version: Literal["2015-12-01"] = Field(default="2015-12-01", alias="Version")
    resource_arns: list[str] = Field(alias="ResourceArns")
    """The Amazon Resource Name (ARN) of the resource."""

    tags: list[TagModel] = Field(alias="Tags")
    """The tags."""


class ActionAddTagsRequestDict(TypedDict):
    action: Literal["AddTags"]
    version: Literal["2015-12-01"]
    resource_arns: list[str]
    tags: list[TagModelDict]

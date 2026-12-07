from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionRemoveTagsRequest(SdkBaseModel):
    action: Literal["RemoveTags"] = Field(default="RemoveTags", alias="Action")
    version: Literal["2015-12-01"] = Field(default="2015-12-01", alias="Version")
    resource_arns: list[str] = Field(alias="ResourceArns")
    """The Amazon Resource Name (ARN) of the resource."""

    tag_keys: list[str] = Field(alias="TagKeys")
    """The tag keys for the tags to remove."""


class ActionRemoveTagsRequestDict(TypedDict):
    action: Literal["RemoveTags"]
    version: Literal["2015-12-01"]
    resource_arns: list[str]
    tag_keys: list[str]

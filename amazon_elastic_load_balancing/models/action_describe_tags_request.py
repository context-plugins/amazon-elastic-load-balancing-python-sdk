from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionDescribeTagsRequest(SdkBaseModel):
    action: Literal["DescribeTags"] = Field(default="DescribeTags", alias="Action")
    version: Literal["2015-12-01"] = Field(default="2015-12-01", alias="Version")
    resource_arns: list[str] = Field(alias="ResourceArns")
    """The Amazon Resource Names (ARN) of the resources. You can specify up to 20 resources in a single call."""


class ActionDescribeTagsRequestDict(TypedDict):
    action: Literal["DescribeTags"]
    version: Literal["2015-12-01"]
    resource_arns: list[str]

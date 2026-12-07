from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionDescribeAccountLimitsRequest(SdkBaseModel):
    action: Literal["DescribeAccountLimits"] = Field(default="DescribeAccountLimits", alias="Action")
    version: Literal["2015-12-01"] = Field(default="2015-12-01", alias="Version")
    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """The marker for the next set of results. (You received this marker from a previous call.)"""

    page_size: Optional[int] = Field(default=UNSET, alias="PageSize")
    """The maximum number of results to return with this call."""


class ActionDescribeAccountLimitsRequestDict(TypedDict):
    action: Literal["DescribeAccountLimits"]
    version: Literal["2015-12-01"]
    marker: NotRequired[str]
    page_size: NotRequired[int]

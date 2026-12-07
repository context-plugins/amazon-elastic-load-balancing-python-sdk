from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .limit import Limit, LimitDict


class DescribeAccountLimitsOutput(SdkBaseModel):
    limits: Optional[list[Limit]] = Field(default=UNSET, alias="Limits")
    """Information about the limits."""

    next_marker: Optional[str] = Field(default=UNSET, alias="NextMarker")
    """If there are additional results, this is the marker for the next set of results. Otherwise, this is null."""


class DescribeAccountLimitsOutputDict(TypedDict):
    limits: NotRequired[list[LimitDict]]
    next_marker: NotRequired[str]

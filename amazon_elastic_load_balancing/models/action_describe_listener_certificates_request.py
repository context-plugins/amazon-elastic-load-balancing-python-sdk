from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionDescribeListenerCertificatesRequest(SdkBaseModel):
    action: Literal["DescribeListenerCertificates"] = Field(default="DescribeListenerCertificates", alias="Action")
    version: Literal["2015-12-01"] = Field(default="2015-12-01", alias="Version")
    listener_arn: str = Field(alias="ListenerArn")
    """The Amazon Resource Names (ARN) of the listener."""

    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """The marker for the next set of results. (You received this marker from a previous call.)"""

    page_size: Optional[int] = Field(default=UNSET, alias="PageSize")
    """The maximum number of results to return with this call."""


class ActionDescribeListenerCertificatesRequestDict(TypedDict):
    action: Literal["DescribeListenerCertificates"]
    version: Literal["2015-12-01"]
    listener_arn: str
    marker: NotRequired[str]
    page_size: NotRequired[int]

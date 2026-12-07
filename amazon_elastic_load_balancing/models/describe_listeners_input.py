from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeListenersInput(SdkBaseModel):
    load_balancer_arn: Optional[str] = Field(default=UNSET, alias="LoadBalancerArn")
    """The Amazon Resource Name (ARN) of the load balancer."""

    listener_arns: Optional[list[str]] = Field(default=UNSET, alias="ListenerArns")
    """The Amazon Resource Names (ARN) of the listeners."""

    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """The marker for the next set of results. (You received this marker from a previous call.)"""

    page_size: Optional[int] = Field(default=UNSET, alias="PageSize")
    """The maximum number of results to return with this call."""


class DescribeListenersInputDict(TypedDict):
    load_balancer_arn: NotRequired[str]
    listener_arns: NotRequired[list[str]]
    marker: NotRequired[str]
    page_size: NotRequired[int]

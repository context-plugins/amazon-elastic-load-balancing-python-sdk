from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeLoadBalancersInput(SdkBaseModel):
    load_balancer_arns: Optional[list[str]] = Field(default=UNSET, alias="LoadBalancerArns")
    """The Amazon Resource Names (ARN) of the load balancers. You can specify up to 20 load balancers in a single
    call."""

    names: Optional[list[str]] = Field(default=UNSET, alias="Names")
    """The names of the load balancers."""

    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """The marker for the next set of results. (You received this marker from a previous call.)"""

    page_size: Optional[int] = Field(default=UNSET, alias="PageSize")
    """The maximum number of results to return with this call."""


class DescribeLoadBalancersInputDict(TypedDict):
    load_balancer_arns: NotRequired[list[str]]
    names: NotRequired[list[str]]
    marker: NotRequired[str]
    page_size: NotRequired[int]

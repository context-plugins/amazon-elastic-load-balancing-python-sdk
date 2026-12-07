from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionDescribeLoadBalancersRequest(SdkBaseModel):
    action: Literal["DescribeLoadBalancers"] = Field(default="DescribeLoadBalancers", alias="Action")
    version: Literal["2015-12-01"] = Field(default="2015-12-01", alias="Version")
    load_balancer_arns: Optional[list[str]] = Field(default=UNSET, alias="LoadBalancerArns")
    """The Amazon Resource Names (ARN) of the load balancers. You can specify up to 20 load balancers in a single
    call."""

    names: Optional[list[str]] = Field(default=UNSET, alias="Names")
    """The names of the load balancers."""

    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """The marker for the next set of results. (You received this marker from a previous call.)"""

    page_size: Optional[int] = Field(default=UNSET, alias="PageSize")
    """The maximum number of results to return with this call."""


class ActionDescribeLoadBalancersRequestDict(TypedDict):
    action: Literal["DescribeLoadBalancers"]
    version: Literal["2015-12-01"]
    load_balancer_arns: NotRequired[list[str]]
    names: NotRequired[list[str]]
    marker: NotRequired[str]
    page_size: NotRequired[int]

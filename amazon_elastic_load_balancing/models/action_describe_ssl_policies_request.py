from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.load_balancer_type import LoadBalancerTypeOrStr


class ActionDescribeSslPoliciesRequest(SdkBaseModel):
    action: Literal["DescribeSSLPolicies"] = Field(default="DescribeSSLPolicies", alias="Action")
    version: Literal["2015-12-01"] = Field(default="2015-12-01", alias="Version")
    names: Optional[list[str]] = Field(default=UNSET, alias="Names")
    """The names of the policies."""

    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """The marker for the next set of results. (You received this marker from a previous call.)"""

    page_size: Optional[int] = Field(default=UNSET, alias="PageSize")
    """The maximum number of results to return with this call."""

    load_balancer_type: Optional[LoadBalancerTypeOrStr] = Field(default=UNSET, alias="LoadBalancerType")
    """The type of load balancer. The default lists the SSL policies for all load balancers."""


class ActionDescribeSslPoliciesRequestDict(TypedDict):
    action: Literal["DescribeSSLPolicies"]
    version: Literal["2015-12-01"]
    names: NotRequired[list[str]]
    marker: NotRequired[str]
    page_size: NotRequired[int]
    load_balancer_type: NotRequired[LoadBalancerTypeOrStr]

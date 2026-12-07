from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.load_balancer_type import LoadBalancerTypeOrStr


class DescribeSslPoliciesInput(SdkBaseModel):
    names: Optional[list[str]] = Field(default=UNSET, alias="Names")
    """The names of the policies."""

    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """The marker for the next set of results. (You received this marker from a previous call.)"""

    page_size: Optional[int] = Field(default=UNSET, alias="PageSize")
    """The maximum number of results to return with this call."""

    load_balancer_type: Optional[LoadBalancerTypeOrStr] = Field(default=UNSET, alias="LoadBalancerType")
    """The type of load balancer. The default lists the SSL policies for all load balancers."""


class DescribeSslPoliciesInputDict(TypedDict):
    names: NotRequired[list[str]]
    marker: NotRequired[str]
    page_size: NotRequired[int]
    load_balancer_type: NotRequired[LoadBalancerTypeOrStr]

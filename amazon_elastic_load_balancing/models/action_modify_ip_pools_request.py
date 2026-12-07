from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.remove_ipam_pool import RemoveIpamPoolOrStr
from .ipam_pools import IpamPools, IpamPoolsDict


class ActionModifyIpPoolsRequest(SdkBaseModel):
    action: Literal["ModifyIpPools"] = Field(default="ModifyIpPools", alias="Action")
    version: Literal["2015-12-01"] = Field(default="2015-12-01", alias="Version")
    load_balancer_arn: str = Field(alias="LoadBalancerArn")
    """The Amazon Resource Name (ARN) of the load balancer."""

    ipam_pools: Optional[IpamPools] = Field(default=UNSET, alias="IpamPools")
    remove_ipam_pools: Optional[list[RemoveIpamPoolOrStr]] = Field(default=UNSET, alias="RemoveIpamPools")
    """Remove the IP pools in use by the load balancer."""


class ActionModifyIpPoolsRequestDict(TypedDict):
    action: Literal["ModifyIpPools"]
    version: Literal["2015-12-01"]
    load_balancer_arn: str
    ipam_pools: NotRequired[IpamPoolsDict]
    remove_ipam_pools: NotRequired[list[RemoveIpamPoolOrStr]]

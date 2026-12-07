from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.remove_ipam_pool import RemoveIpamPoolOrStr
from .ipam_pools import IpamPools, IpamPoolsDict


class ModifyIpPoolsInput(SdkBaseModel):
    load_balancer_arn: str = Field(alias="LoadBalancerArn")
    """The Amazon Resource Name (ARN) of the load balancer."""

    ipam_pools: Optional[IpamPools] = Field(default=UNSET, alias="IpamPools")
    remove_ipam_pools: Optional[list[RemoveIpamPoolOrStr]] = Field(default=UNSET, alias="RemoveIpamPools")
    """Remove the IP pools in use by the load balancer."""


class ModifyIpPoolsInputDict(TypedDict):
    load_balancer_arn: str
    ipam_pools: NotRequired[IpamPoolsDict]
    remove_ipam_pools: NotRequired[list[RemoveIpamPoolOrStr]]

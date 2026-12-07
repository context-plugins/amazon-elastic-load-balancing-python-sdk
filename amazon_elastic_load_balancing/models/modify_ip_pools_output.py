from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ipam_pools import IpamPools, IpamPoolsDict


class ModifyIpPoolsOutput(SdkBaseModel):
    ipam_pools: Optional[IpamPools] = Field(default=UNSET, alias="IpamPools")


class ModifyIpPoolsOutputDict(TypedDict):
    ipam_pools: NotRequired[IpamPoolsDict]

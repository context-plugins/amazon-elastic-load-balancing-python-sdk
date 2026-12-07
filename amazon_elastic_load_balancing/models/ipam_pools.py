from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class IpamPools(SdkBaseModel):
    ipv4_ipam_pool_id: Optional[str] = Field(default=UNSET, alias="Ipv4IpamPoolId")
    """The ID of the IPv4 IPAM pool."""


class IpamPoolsDict(TypedDict):
    ipv4_ipam_pool_id: NotRequired[str]

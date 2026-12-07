from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LoadBalancerAddress(SdkBaseModel):
    ip_address: Optional[str] = Field(default=UNSET, alias="IpAddress")
    """The static IP address."""

    allocation_id: Optional[str] = Field(default=UNSET, alias="AllocationId")
    """[Network Load Balancers] The allocation ID of the Elastic IP address for an internal-facing load balancer."""

    private_i_pv4_address: Optional[str] = Field(default=UNSET, alias="PrivateIPv4Address")
    """[Network Load Balancers] The private IPv4 address for an internal load balancer."""

    i_pv6_address: Optional[str] = Field(default=UNSET, alias="IPv6Address")
    """[Network Load Balancers] The IPv6 address."""


class LoadBalancerAddressDict(TypedDict):
    ip_address: NotRequired[str]
    allocation_id: NotRequired[str]
    private_i_pv4_address: NotRequired[str]
    i_pv6_address: NotRequired[str]

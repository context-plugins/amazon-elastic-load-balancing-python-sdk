from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SubnetMapping(SdkBaseModel):
    subnet_id: Optional[str] = Field(default=UNSET, alias="SubnetId")
    """The ID of the subnet."""

    allocation_id: Optional[str] = Field(default=UNSET, alias="AllocationId")
    """[Network Load Balancers] The allocation ID of the Elastic IP address for an internet-facing load balancer."""

    private_i_pv4_address: Optional[str] = Field(default=UNSET, alias="PrivateIPv4Address")
    """[Network Load Balancers] The private IPv4 address for an internal load balancer."""

    i_pv6_address: Optional[str] = Field(default=UNSET, alias="IPv6Address")
    """[Network Load Balancers] The IPv6 address."""

    source_nat_ipv6_prefix: Optional[str] = Field(default=UNSET, alias="SourceNatIpv6Prefix")
    """[Network Load Balancers with UDP listeners] The IPv6 prefix to use for source NAT. Specify an IPv6 prefix (/80
    netmask) from the subnet CIDR block or auto_assigned to use an IPv6 prefix selected at random from the subnet CIDR
    block."""


class SubnetMappingDict(TypedDict):
    subnet_id: NotRequired[str]
    allocation_id: NotRequired[str]
    private_i_pv4_address: NotRequired[str]
    i_pv6_address: NotRequired[str]
    source_nat_ipv6_prefix: NotRequired[str]

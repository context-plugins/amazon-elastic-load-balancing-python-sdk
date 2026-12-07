from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .load_balancer_address import LoadBalancerAddress, LoadBalancerAddressDict


class AvailabilityZone(SdkBaseModel):
    zone_name: Optional[str] = Field(default=UNSET, alias="ZoneName")
    """The name of the Availability Zone."""

    subnet_id: Optional[str] = Field(default=UNSET, alias="SubnetId")
    """The ID of the subnet. You can specify one subnet per Availability Zone."""

    outpost_id: Optional[str] = Field(default=UNSET, alias="OutpostId")
    """[Application Load Balancers on Outposts] The ID of the Outpost."""

    load_balancer_addresses: Optional[list[LoadBalancerAddress]] = Field(default=UNSET, alias="LoadBalancerAddresses")
    """[Network Load Balancers] If you need static IP addresses for your load balancer, you can specify one Elastic IP
    address per Availability Zone when you create an internal-facing load balancer. For internal load balancers, you can
    specify a private IP address from the IPv4 range of the subnet."""

    source_nat_ipv6_prefixes: Optional[list[str]] = Field(default=UNSET, alias="SourceNatIpv6Prefixes")
    """[Network Load Balancers with UDP listeners] The IPv6 prefixes to use for source NAT. For each subnet, specify an
    IPv6 prefix (/80 netmask) from the subnet CIDR block or auto_assigned to use an IPv6 prefix selected at random from
    the subnet CIDR block."""


class AvailabilityZoneDict(TypedDict):
    zone_name: NotRequired[str]
    subnet_id: NotRequired[str]
    outpost_id: NotRequired[str]
    load_balancer_addresses: NotRequired[list[LoadBalancerAddressDict]]
    source_nat_ipv6_prefixes: NotRequired[list[str]]

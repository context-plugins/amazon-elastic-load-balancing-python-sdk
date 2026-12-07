from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.enable_prefix_for_ipv6_source_nat import EnablePrefixForIpv6SourceNatOrStr
from .enums.ip_address_type_without_ipv6 import IpAddressTypeWithoutIpv6OrStr
from .subnet_mapping import SubnetMapping, SubnetMappingDict


class ActionSetSubnetsRequest(SdkBaseModel):
    action: Literal["SetSubnets"] = Field(default="SetSubnets", alias="Action")
    version: Literal["2015-12-01"] = Field(default="2015-12-01", alias="Version")
    load_balancer_arn: str = Field(alias="LoadBalancerArn")
    """The Amazon Resource Name (ARN) of the load balancer."""

    subnets: Optional[list[str]] = Field(default=UNSET, alias="Subnets")
    """The IDs of the public subnets. You can specify only one subnet per Availability Zone. You must specify either
    subnets or subnet mappings. [Application Load Balancers] You must specify subnets from at least two Availability
    Zones. [Application Load Balancers on Outposts] You must specify one Outpost subnet. [Application Load Balancers on
    Local Zones] You can specify subnets from one or more Local Zones. [Network Load Balancers] You can specify subnets
    from one or more Availability Zones. [Gateway Load Balancers] You can specify subnets from one or more Availability
    Zones. You must include all s"""

    subnet_mappings: Optional[list[SubnetMapping]] = Field(default=UNSET, alias="SubnetMappings")
    """The IDs of the public subnets. You can specify only one subnet per Availability Zone. You must specify either
    subnets or subnet mappings. [Application Load Balancers] You must specify subnets from at least two Availability
    Zones. You can't specify Elastic IP addresses for your subnets. [Application Load Balancers on Outposts] You must
    specify one Outpost subnet. [Application Load Balancers on Local Zones] You can specify subnets from one or more
    Local Zones. [Network Load Balancers] You can specify subnets from one or more Availability Zones. You can specify
    one Elastic IP address per subnet i"""

    ip_address_type: Optional[IpAddressTypeWithoutIpv6OrStr] = Field(default=UNSET, alias="IpAddressType")
    """The IP address type. [Application Load Balancers] The possible values are ipv4 (IPv4 addresses), dualstack (IPv4
    and IPv6 addresses), and dualstack-without-public-ipv4 (public IPv6 addresses and private IPv4 and IPv6 addresses).
    [Network Load Balancers and Gateway Load Balancers] The possible values are ipv4 (IPv4 addresses) and dualstack
    (IPv4 and IPv6 addresses)."""

    enable_prefix_for_ipv6_source_nat: Optional[EnablePrefixForIpv6SourceNatOrStr] = Field(
        default=UNSET, alias="EnablePrefixForIpv6SourceNat"
    )
    """[Network Load Balancers with UDP listeners] Indicates whether to use an IPv6 prefix from each subnet for source
    NAT. The IP address type must be dualstack. The default value is off."""


class ActionSetSubnetsRequestDict(TypedDict):
    action: Literal["SetSubnets"]
    version: Literal["2015-12-01"]
    load_balancer_arn: str
    subnets: NotRequired[list[str]]
    subnet_mappings: NotRequired[list[SubnetMappingDict]]
    ip_address_type: NotRequired[IpAddressTypeWithoutIpv6OrStr]
    enable_prefix_for_ipv6_source_nat: NotRequired[EnablePrefixForIpv6SourceNatOrStr]

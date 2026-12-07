from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.enable_prefix_for_ipv6_source_nat import EnablePrefixForIpv6SourceNatOrStr
from .enums.ip_address_type import IpAddressTypeOrStr
from .enums.scheme import SchemeOrStr
from .enums.type_elastic_load_balancing_load_balancers_api import TypeElasticLoadBalancingLoadBalancersApiOrStr
from .ipam_pools import IpamPools, IpamPoolsDict
from .subnet_mapping import SubnetMapping, SubnetMappingDict
from .tag_model import TagModel, TagModelDict


class ActionCreateLoadBalancerRequest(SdkBaseModel):
    action: Literal["CreateLoadBalancer"] = Field(default="CreateLoadBalancer", alias="Action")
    version: Literal["2015-12-01"] = Field(default="2015-12-01", alias="Version")
    name: str = Field(alias="Name")
    """The name of the load balancer. This name must be unique per region per account, can have a maximum of 32
    characters, must contain only alphanumeric characters or hyphens, must not begin or end with a hyphen, and must not
    begin with "internal-"."""

    subnets: Optional[list[str]] = Field(default=UNSET, alias="Subnets")
    """The IDs of the subnets. You can specify only one subnet per Availability Zone. You must specify either subnets or
    subnet mappings, but not both. To specify an Elastic IP address, specify subnet mappings instead of subnets.
    [Application Load Balancers] You must specify subnets from at least two Availability Zones. [Application Load
    Balancers on Outposts] You must specify one Outpost subnet. [Application Load Balancers on Local Zones] You can
    specify subnets from one or more Local Zones. [Network Load Balancers and Gateway Load Balancers] You can specify
    subnets from one or more Availability Zon"""

    subnet_mappings: Optional[list[SubnetMapping]] = Field(default=UNSET, alias="SubnetMappings")
    """The IDs of the subnets. You can specify only one subnet per Availability Zone. You must specify either subnets or
    subnet mappings, but not both. [Application Load Balancers] You must specify subnets from at least two Availability
    Zones. You can't specify Elastic IP addresses for your subnets. [Application Load Balancers on Outposts] You must
    specify one Outpost subnet. [Application Load Balancers on Local Zones] You can specify subnets from one or more
    Local Zones. [Network Load Balancers] You can specify subnets from one or more Availability Zones. You can specify
    one Elastic IP address per s"""

    security_groups: Optional[list[str]] = Field(default=UNSET, alias="SecurityGroups")
    """[Application Load Balancers and Network Load Balancers] The IDs of the security groups for the load balancer."""

    scheme: Optional[SchemeOrStr] = Field(default=UNSET, alias="Scheme")
    """The nodes of an Internet-facing load balancer have public IP addresses. The DNS name of an Internet-facing load
    balancer is publicly resolvable to the public IP addresses of the nodes. Therefore, Internet-facing load balancers
    can route requests from clients over the internet. The nodes of an internal load balancer have only private IP
    addresses. The DNS name of an internal load balancer is publicly resolvable to the private IP addresses of the
    nodes. Therefore, internal load balancers can route requests only from clients with access to the VPC for the load
    balancer. The default is an Internet"""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags to assign to the load balancer."""

    type_: Optional[TypeElasticLoadBalancingLoadBalancersApiOrStr] = Field(default=UNSET, alias="Type")
    """The type of load balancer. The default is application."""

    ip_address_type: Optional[IpAddressTypeOrStr] = Field(default=UNSET, alias="IpAddressType")
    """The IP address type. Internal load balancers must use ipv4. [Application Load Balancers] The possible values are
    ipv4 (IPv4 addresses), dualstack (IPv4 and IPv6 addresses), and dualstack-without-public-ipv4 (public IPv6 addresses
    and private IPv4 and IPv6 addresses). [Network Load Balancers and Gateway Load Balancers] The possible values are
    ipv4 (IPv4 addresses) and dualstack (IPv4 and IPv6 addresses)."""

    customer_owned_ipv4_pool: Optional[str] = Field(default=UNSET, alias="CustomerOwnedIpv4Pool")
    """[Application Load Balancers on Outposts] The ID of the customer-owned address pool (CoIP pool)."""

    enable_prefix_for_ipv6_source_nat: Optional[EnablePrefixForIpv6SourceNatOrStr] = Field(
        default=UNSET, alias="EnablePrefixForIpv6SourceNat"
    )
    """[Network Load Balancers with UDP listeners] Indicates whether to use an IPv6 prefix from each subnet for source
    NAT. The IP address type must be dualstack. The default value is off."""

    ipam_pools: Optional[IpamPools] = Field(default=UNSET, alias="IpamPools")


class ActionCreateLoadBalancerRequestDict(TypedDict):
    action: Literal["CreateLoadBalancer"]
    version: Literal["2015-12-01"]
    name: str
    subnets: NotRequired[list[str]]
    subnet_mappings: NotRequired[list[SubnetMappingDict]]
    security_groups: NotRequired[list[str]]
    scheme: NotRequired[SchemeOrStr]
    tags: NotRequired[list[TagModelDict]]
    type_: NotRequired[TypeElasticLoadBalancingLoadBalancersApiOrStr]
    ip_address_type: NotRequired[IpAddressTypeOrStr]
    customer_owned_ipv4_pool: NotRequired[str]
    enable_prefix_for_ipv6_source_nat: NotRequired[EnablePrefixForIpv6SourceNatOrStr]
    ipam_pools: NotRequired[IpamPoolsDict]

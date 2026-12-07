from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .availability_zone import AvailabilityZone, AvailabilityZoneDict
from .enums.enable_prefix_for_ipv6_source_nat import EnablePrefixForIpv6SourceNatOrStr
from .enums.ip_address_type_load_balancer import IpAddressTypeLoadBalancerOrStr
from .enums.scheme_load_balancer import SchemeLoadBalancerOrStr
from .enums.type_load_balancer import TypeLoadBalancerOrStr
from .ipam_pools import IpamPools, IpamPoolsDict
from .load_balancer_state import LoadBalancerState, LoadBalancerStateDict


class LoadBalancer(SdkBaseModel):
    load_balancer_arn: Optional[str] = Field(default=UNSET, alias="LoadBalancerArn")
    """The Amazon Resource Name (ARN) of the load balancer."""

    dns_name: Optional[str] = Field(default=UNSET, alias="DNSName")
    """The public DNS name of the load balancer."""

    canonical_hosted_zone_id: Optional[str] = Field(default=UNSET, alias="CanonicalHostedZoneId")
    """The ID of the Amazon Route 53 hosted zone associated with the load balancer."""

    created_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedTime")
    """The date and time the load balancer was created."""

    load_balancer_name: Optional[str] = Field(default=UNSET, alias="LoadBalancerName")
    """The name of the load balancer."""

    scheme: Optional[SchemeLoadBalancerOrStr] = Field(default=UNSET, alias="Scheme")
    """The nodes of an Internet-facing load balancer have public IP addresses. The DNS name of an Internet-facing load
    balancer is publicly resolvable to the public IP addresses of the nodes. Therefore, Internet-facing load balancers
    can route requests from clients over the internet. The nodes of an internal load balancer have only private IP
    addresses. The DNS name of an internal load balancer is publicly resolvable to the private IP addresses of the
    nodes. Therefore, internal load balancers can route requests only from clients with access to the VPC for the load
    balancer."""

    vpc_id: Optional[str] = Field(default=UNSET, alias="VpcId")
    """The ID of the VPC for the load balancer."""

    state: Optional[LoadBalancerState] = Field(default=UNSET, alias="State")
    type_: Optional[TypeLoadBalancerOrStr] = Field(default=UNSET, alias="Type")
    """The type of load balancer."""

    availability_zones: Optional[list[AvailabilityZone]] = Field(default=UNSET, alias="AvailabilityZones")
    """The subnets for the load balancer."""

    security_groups: Optional[list[str]] = Field(default=UNSET, alias="SecurityGroups")
    """The IDs of the security groups for the load balancer."""

    ip_address_type: Optional[IpAddressTypeLoadBalancerOrStr] = Field(default=UNSET, alias="IpAddressType")
    """The type of IP addresses used for public or private connections by the subnets attached to your load balancer.
    [Application Load Balancers] The possible values are ipv4 (IPv4 addresses), dualstack (IPv4 and IPv6 addresses), and
    dualstack-without-public-ipv4 (public IPv6 addresses and private IPv4 and IPv6 addresses). [Network Load Balancers
    and Gateway Load Balancers] The possible values are ipv4 (IPv4 addresses) and dualstack (IPv4 and IPv6
    addresses)."""

    customer_owned_ipv4_pool: Optional[str] = Field(default=UNSET, alias="CustomerOwnedIpv4Pool")
    """[Application Load Balancers on Outposts] The ID of the customer-owned address pool."""

    enforce_security_group_inbound_rules_on_private_link_traffic: Optional[str] = Field(
        default=UNSET, alias="EnforceSecurityGroupInboundRulesOnPrivateLinkTraffic"
    )
    """Indicates whether to evaluate inbound security group rules for traffic sent to a Network Load Balancer through
    Amazon Web Services PrivateLink."""

    enable_prefix_for_ipv6_source_nat: Optional[EnablePrefixForIpv6SourceNatOrStr] = Field(
        default=UNSET, alias="EnablePrefixForIpv6SourceNat"
    )
    """[Network Load Balancers with UDP listeners] Indicates whether to use an IPv6 prefix from each subnet for source
    NAT. The IP address type must be dualstack. The default value is off."""

    ipam_pools: Optional[IpamPools] = Field(default=UNSET, alias="IpamPools")


class LoadBalancerDict(TypedDict):
    load_balancer_arn: NotRequired[str]
    dns_name: NotRequired[str]
    canonical_hosted_zone_id: NotRequired[str]
    created_time: NotRequired[RFC3339DateTime]
    load_balancer_name: NotRequired[str]
    scheme: NotRequired[SchemeLoadBalancerOrStr]
    vpc_id: NotRequired[str]
    state: NotRequired[LoadBalancerStateDict]
    type_: NotRequired[TypeLoadBalancerOrStr]
    availability_zones: NotRequired[list[AvailabilityZoneDict]]
    security_groups: NotRequired[list[str]]
    ip_address_type: NotRequired[IpAddressTypeLoadBalancerOrStr]
    customer_owned_ipv4_pool: NotRequired[str]
    enforce_security_group_inbound_rules_on_private_link_traffic: NotRequired[str]
    enable_prefix_for_ipv6_source_nat: NotRequired[EnablePrefixForIpv6SourceNatOrStr]
    ipam_pools: NotRequired[IpamPoolsDict]

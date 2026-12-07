from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IpAddressTypeLoadBalancer(str, Enum):
    """The type of IP addresses used for public or private connections by the subnets attached to your load balancer.
    [Application Load Balancers] The possible values are ipv4 (IPv4 addresses), dualstack (IPv4 and IPv6 addresses), and
    dualstack-without-public-ipv4 (public IPv6 addresses and private IPv4 and IPv6 addresses). [Network Load Balancers
    and Gateway Load Balancers] The possible values are ipv4 (IPv4 addresses) and dualstack (IPv4 and IPv6
    addresses)."""

    IPV4 = "ipv4"
    DUALSTACK = "dualstack"
    DUALSTACK_WITHOUT_PUBLIC_IPV4 = "dualstack-without-public-ipv4"

    __str__ = str.__str__


IpAddressTypeLoadBalancerOrStr: TypeAlias = Annotated[
    IpAddressTypeLoadBalancer | str, open_enum_validator(IpAddressTypeLoadBalancer)
]

from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IpAddressTypeElasticLoadBalancingOperationsApi(str, Enum):
    """The IP address type for Network Load Balancers. The valid values are: ipv4 – IPv4 addresses only. ipv6 – IPv6
    addresses only."""

    IPV4 = "ipv4"
    IPV6 = "ipv6"

    __str__ = str.__str__


IpAddressTypeElasticLoadBalancingOperationsApiOrStr: TypeAlias = Annotated[
    IpAddressTypeElasticLoadBalancingOperationsApi | str,
    open_enum_validator(IpAddressTypeElasticLoadBalancingOperationsApi),
]

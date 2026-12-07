from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IpAddressTypeElasticLoadBalancingTargetGroupsApi(str, Enum):
    """The IP address type. The default value is ipv4."""

    IPV4 = "ipv4"
    IPV6 = "ipv6"

    __str__ = str.__str__


IpAddressTypeElasticLoadBalancingTargetGroupsApiOrStr: TypeAlias = Annotated[
    IpAddressTypeElasticLoadBalancingTargetGroupsApi | str,
    open_enum_validator(IpAddressTypeElasticLoadBalancingTargetGroupsApi),
]

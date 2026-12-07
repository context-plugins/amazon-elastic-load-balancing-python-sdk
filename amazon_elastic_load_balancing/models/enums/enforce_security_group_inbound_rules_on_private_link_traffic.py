from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EnforceSecurityGroupInboundRulesOnPrivateLinkTraffic(str, Enum):
    """Indicates whether to evaluate inbound security group rules for traffic sent to a Network Load Balancer through
    Amazon Web Services PrivateLink. Applies only if the load balancer has an associated security group. The default is
    on."""

    ON = "on"
    OFF = "off"

    __str__ = str.__str__


EnforceSecurityGroupInboundRulesOnPrivateLinkTrafficOrStr: TypeAlias = Annotated[
    EnforceSecurityGroupInboundRulesOnPrivateLinkTraffic | str,
    open_enum_validator(EnforceSecurityGroupInboundRulesOnPrivateLinkTraffic),
]

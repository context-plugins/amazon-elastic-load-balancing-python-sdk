from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EnforceSecurityGroupInboundRulesOnPrivateLinkTrafficSetSecurityGroupsOutput(str, Enum):
    """Indicates whether to evaluate inbound security group rules for traffic sent to a Network Load Balancer through
    Amazon Web Services PrivateLink."""

    ON = "on"
    OFF = "off"

    __str__ = str.__str__


EnforceSecurityGroupInboundRulesOnPrivateLinkTrafficSetSecurityGroupsOutputOrStr: TypeAlias = Annotated[
    EnforceSecurityGroupInboundRulesOnPrivateLinkTrafficSetSecurityGroupsOutput | str,
    open_enum_validator(EnforceSecurityGroupInboundRulesOnPrivateLinkTrafficSetSecurityGroupsOutput),
]

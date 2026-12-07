from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.ip_address_type_elastic_load_balancing_operations_api import (
    IpAddressTypeElasticLoadBalancingOperationsApiOrStr,
)


class SourceIpConditionConfig(SdkBaseModel):
    values: Optional[list[str]] = Field(default=UNSET, alias="Values")
    """The source IP addresses, in CIDR format. You can use both IPv4 and IPv6 addresses. Wildcards are not supported.
    If you specify multiple addresses, the condition is satisfied if the source IP address of the request matches one of
    the CIDR blocks. This condition is not satisfied by the addresses in the X-Forwarded-For header. To search for
    addresses in the X-Forwarded-For header, use an HTTP header condition. The total number of values must be less than,
    or equal to five."""

    ip_address_type: Optional[IpAddressTypeElasticLoadBalancingOperationsApiOrStr] = Field(
        default=UNSET, alias="IpAddressType"
    )
    """The IP address type for Network Load Balancers. The valid values are: ipv4 – IPv4 addresses only. ipv6 – IPv6
    addresses only."""


class SourceIpConditionConfigDict(TypedDict):
    values: NotRequired[list[str]]
    ip_address_type: NotRequired[IpAddressTypeElasticLoadBalancingOperationsApiOrStr]

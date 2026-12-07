from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .availability_zone import AvailabilityZone, AvailabilityZoneDict
from .enums.enable_prefix_for_ipv6_source_nat_set_subnets_output import (
    EnablePrefixForIpv6SourceNatSetSubnetsOutputOrStr,
)
from .enums.ip_address_type_dualstackwithoutpublicipv4 import IpAddressTypeDualstackwithoutpublicipv4OrStr


class SetSubnetsOutput(SdkBaseModel):
    availability_zones: Optional[list[AvailabilityZone]] = Field(default=UNSET, alias="AvailabilityZones")
    """Information about the subnets."""

    ip_address_type: Optional[IpAddressTypeDualstackwithoutpublicipv4OrStr] = Field(
        default=UNSET, alias="IpAddressType"
    )
    """The IP address type."""

    enable_prefix_for_ipv6_source_nat: Optional[EnablePrefixForIpv6SourceNatSetSubnetsOutputOrStr] = Field(
        default=UNSET, alias="EnablePrefixForIpv6SourceNat"
    )
    """[Network Load Balancers] Indicates whether to use an IPv6 prefix from each subnet for source NAT."""


class SetSubnetsOutputDict(TypedDict):
    availability_zones: NotRequired[list[AvailabilityZoneDict]]
    ip_address_type: NotRequired[IpAddressTypeDualstackwithoutpublicipv4OrStr]
    enable_prefix_for_ipv6_source_nat: NotRequired[EnablePrefixForIpv6SourceNatSetSubnetsOutputOrStr]

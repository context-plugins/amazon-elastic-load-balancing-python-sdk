from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EnablePrefixForIpv6SourceNat(str, Enum):
    """[Network Load Balancers with UDP listeners] Indicates whether to use an IPv6 prefix from each subnet for source
    NAT. The IP address type must be dualstack. The default value is off."""

    ON = "on"
    OFF = "off"

    __str__ = str.__str__


EnablePrefixForIpv6SourceNatOrStr: TypeAlias = Annotated[
    EnablePrefixForIpv6SourceNat | str, open_enum_validator(EnablePrefixForIpv6SourceNat)
]

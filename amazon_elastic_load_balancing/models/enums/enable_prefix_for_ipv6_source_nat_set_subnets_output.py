from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EnablePrefixForIpv6SourceNatSetSubnetsOutput(str, Enum):
    """[Network Load Balancers] Indicates whether to use an IPv6 prefix from each subnet for source NAT."""

    ON = "on"
    OFF = "off"

    __str__ = str.__str__


EnablePrefixForIpv6SourceNatSetSubnetsOutputOrStr: TypeAlias = Annotated[
    EnablePrefixForIpv6SourceNatSetSubnetsOutput | str,
    open_enum_validator(EnablePrefixForIpv6SourceNatSetSubnetsOutput),
]

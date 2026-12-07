from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IpAddressTypeDualstackwithoutpublicipv4(str, Enum):
    """The IP address type."""

    IPV4 = "ipv4"
    DUALSTACK = "dualstack"
    DUALSTACK_WITHOUT_PUBLIC_IPV4 = "dualstack-without-public-ipv4"

    __str__ = str.__str__


IpAddressTypeDualstackwithoutpublicipv4OrStr: TypeAlias = Annotated[
    IpAddressTypeDualstackwithoutpublicipv4 | str, open_enum_validator(IpAddressTypeDualstackwithoutpublicipv4)
]

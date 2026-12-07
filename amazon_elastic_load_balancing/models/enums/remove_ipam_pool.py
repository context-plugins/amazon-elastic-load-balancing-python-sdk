from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RemoveIpamPool(str, Enum):
    IPV4 = "ipv4"

    __str__ = str.__str__


RemoveIpamPoolOrStr: TypeAlias = Annotated[RemoveIpamPool | str, open_enum_validator(RemoveIpamPool)]

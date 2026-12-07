from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeLoadBalancer(str, Enum):
    """The type of load balancer."""

    APPLICATION = "application"
    NETWORK = "network"
    GATEWAY = "gateway"

    __str__ = str.__str__


TypeLoadBalancerOrStr: TypeAlias = Annotated[TypeLoadBalancer | str, open_enum_validator(TypeLoadBalancer)]

from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LoadBalancerType(str, Enum):
    """The type of load balancer. The default lists the SSL policies for all load balancers."""

    APPLICATION = "application"
    NETWORK = "network"
    GATEWAY = "gateway"

    __str__ = str.__str__


LoadBalancerTypeOrStr: TypeAlias = Annotated[LoadBalancerType | str, open_enum_validator(LoadBalancerType)]

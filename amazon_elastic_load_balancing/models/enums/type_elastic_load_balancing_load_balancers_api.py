from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeElasticLoadBalancingLoadBalancersApi(str, Enum):
    """The type of load balancer. The default is application."""

    APPLICATION = "application"
    NETWORK = "network"
    GATEWAY = "gateway"

    __str__ = str.__str__


TypeElasticLoadBalancingLoadBalancersApiOrStr: TypeAlias = Annotated[
    TypeElasticLoadBalancingLoadBalancersApi | str, open_enum_validator(TypeElasticLoadBalancingLoadBalancersApi)
]

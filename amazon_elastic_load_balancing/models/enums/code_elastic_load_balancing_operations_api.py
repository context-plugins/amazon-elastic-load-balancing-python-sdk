from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CodeElasticLoadBalancingOperationsApi(str, Enum):
    """The status code."""

    PROVISIONED = "provisioned"
    PENDING = "pending"
    REBALANCING = "rebalancing"
    FAILED = "failed"

    __str__ = str.__str__


CodeElasticLoadBalancingOperationsApiOrStr: TypeAlias = Annotated[
    CodeElasticLoadBalancingOperationsApi | str, open_enum_validator(CodeElasticLoadBalancingOperationsApi)
]

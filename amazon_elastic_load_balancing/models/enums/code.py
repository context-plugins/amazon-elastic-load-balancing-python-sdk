from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Code(str, Enum):
    """The state code. The initial state of the load balancer is provisioning. After the load balancer is fully set up
    and ready to route traffic, its state is active. If load balancer is routing traffic but does not have the resources
    it needs to scale, its state isactive_impaired. If the load balancer could not be set up, its state is failed."""

    ACTIVE = "active"
    PROVISIONING = "provisioning"
    ACTIVE_IMPAIRED = "active_impaired"
    FAILED = "failed"

    __str__ = str.__str__


CodeOrStr: TypeAlias = Annotated[Code | str, open_enum_validator(Code)]

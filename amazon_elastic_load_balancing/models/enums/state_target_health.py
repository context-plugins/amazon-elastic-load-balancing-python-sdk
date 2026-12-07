from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateTargetHealth(str, Enum):
    """The state of the target."""

    INITIAL = "initial"
    HEALTHY = "healthy"
    UNHEALTHY = "unhealthy"
    UNHEALTHY_DRAINING = "unhealthy.draining"
    UNUSED = "unused"
    DRAINING = "draining"
    UNAVAILABLE = "unavailable"

    __str__ = str.__str__


StateTargetHealthOrStr: TypeAlias = Annotated[StateTargetHealth | str, open_enum_validator(StateTargetHealth)]

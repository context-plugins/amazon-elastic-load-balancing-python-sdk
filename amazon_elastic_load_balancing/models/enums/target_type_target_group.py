from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TargetTypeTargetGroup(str, Enum):
    """The type of target that you must specify when registering targets with this target group. The possible values are
    instance (register targets by instance ID), ip (register targets by IP address), lambda (register a single Lambda
    function as a target), or alb (register a single Application Load Balancer as a target)."""

    INSTANCE = "instance"
    IP = "ip"
    LAMBDA = "lambda"
    ALB = "alb"

    __str__ = str.__str__


TargetTypeTargetGroupOrStr: TypeAlias = Annotated[
    TargetTypeTargetGroup | str, open_enum_validator(TargetTypeTargetGroup)
]

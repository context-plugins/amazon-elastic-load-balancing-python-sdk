from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MitigationInEffect(str, Enum):
    """Indicates whether anomaly mitigation is in progress."""

    YES = "yes"
    NO = "no"

    __str__ = str.__str__


MitigationInEffectOrStr: TypeAlias = Annotated[MitigationInEffect | str, open_enum_validator(MitigationInEffect)]

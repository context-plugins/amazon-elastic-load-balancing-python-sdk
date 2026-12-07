from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Reason(str, Enum):
    """The reason code for the state."""

    ADMINISTRATIVE_OVERRIDE_UNKNOWN = "AdministrativeOverride.Unknown"
    ADMINISTRATIVE_OVERRIDE_NO_OVERRIDE = "AdministrativeOverride.NoOverride"
    ADMINISTRATIVE_OVERRIDE_ZONAL_SHIFT_ACTIVE = "AdministrativeOverride.ZonalShiftActive"
    ADMINISTRATIVE_OVERRIDE_ZONAL_SHIFT_DELEGATED_TO_DNS = "AdministrativeOverride.ZonalShiftDelegatedToDns"

    __str__ = str.__str__


ReasonOrStr: TypeAlias = Annotated[Reason | str, open_enum_validator(Reason)]

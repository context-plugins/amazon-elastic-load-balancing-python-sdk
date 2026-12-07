from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AdvertiseTrustStoreCaNames(str, Enum):
    """Indicates whether trust store CA certificate names are advertised."""

    ON = "on"
    OFF = "off"

    __str__ = str.__str__


AdvertiseTrustStoreCaNamesOrStr: TypeAlias = Annotated[
    AdvertiseTrustStoreCaNames | str, open_enum_validator(AdvertiseTrustStoreCaNames)
]

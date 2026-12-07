from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TrustStoreAssociationStatus(str, Enum):
    """Indicates a shared trust stores association status."""

    ACTIVE = "active"
    REMOVED = "removed"

    __str__ = str.__str__


TrustStoreAssociationStatusOrStr: TypeAlias = Annotated[
    TrustStoreAssociationStatus | str, open_enum_validator(TrustStoreAssociationStatus)
]

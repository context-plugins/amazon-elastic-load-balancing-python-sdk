from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RevocationType(str, Enum):
    """The type of revocation file."""

    CRL = "CRL"

    __str__ = str.__str__


RevocationTypeOrStr: TypeAlias = Annotated[RevocationType | str, open_enum_validator(RevocationType)]

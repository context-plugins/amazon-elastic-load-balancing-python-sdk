from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OnUnauthenticatedRequest(str, Enum):
    """The behavior if the user is not authenticated. The following are possible values: deny - Return an HTTP 401
    Unauthorized error. allow - Allow the request to be forwarded to the target. authenticate - Redirect the request to
    the IdP authorization endpoint. This is the default value."""

    DENY = "deny"
    ALLOW = "allow"
    AUTHENTICATE = "authenticate"

    __str__ = str.__str__


OnUnauthenticatedRequestOrStr: TypeAlias = Annotated[
    OnUnauthenticatedRequest | str, open_enum_validator(OnUnauthenticatedRequest)
]

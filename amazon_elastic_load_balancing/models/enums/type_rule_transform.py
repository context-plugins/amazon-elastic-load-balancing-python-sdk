from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeRuleTransform(str, Enum):
    """The type of transform. host-header-rewrite - Rewrite the host header. url-rewrite - Rewrite the request URL."""

    HOST_HEADER_REWRITE = "host-header-rewrite"
    URL_REWRITE = "url-rewrite"

    __str__ = str.__str__


TypeRuleTransformOrStr: TypeAlias = Annotated[TypeRuleTransform | str, open_enum_validator(TypeRuleTransform)]

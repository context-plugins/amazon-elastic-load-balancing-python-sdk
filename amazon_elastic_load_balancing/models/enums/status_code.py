from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusCode(str, Enum):
    """The HTTP redirect code. The redirect is either permanent (HTTP 301) or temporary (HTTP 302)."""

    HTTP_301 = "HTTP_301"
    HTTP_302 = "HTTP_302"

    __str__ = str.__str__


StatusCodeOrStr: TypeAlias = Annotated[StatusCode | str, open_enum_validator(StatusCode)]

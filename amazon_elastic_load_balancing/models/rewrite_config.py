from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class RewriteConfig(SdkBaseModel):
    regex: str = Field(alias="Regex")
    """The regular expression to match in the input string. The maximum length of the string is 1,024 characters."""

    replace: str = Field(alias="Replace")
    """The replacement string to use when rewriting the matched input. The maximum length of the string is 1,024
    characters. You can specify capture groups in the regular expression (for example, $1 and $2)."""


class RewriteConfigDict(TypedDict):
    regex: str
    replace: str

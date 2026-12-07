from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PathPatternConditionConfig(SdkBaseModel):
    values: Optional[list[str]] = Field(default=UNSET, alias="Values")
    """The path patterns to compare against the request URL. The maximum length of each string is 128 characters. The
    comparison is case sensitive. The following wildcard characters are supported: * (matches 0 or more characters) and
    ? (matches exactly 1 character). If you specify multiple strings, the condition is satisfied if one of them matches
    the request URL. The path pattern is compared only to the path of the URL, not to its query string. To compare
    against the query string, use a query string condition."""

    regex_values: Optional[list[str]] = Field(default=UNSET, alias="RegexValues")
    """The regular expressions to compare against the request URL. The maximum length of each string is 128
    characters."""


class PathPatternConditionConfigDict(TypedDict):
    values: NotRequired[list[str]]
    regex_values: NotRequired[list[str]]

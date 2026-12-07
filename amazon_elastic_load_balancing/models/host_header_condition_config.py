from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class HostHeaderConditionConfig(SdkBaseModel):
    values: Optional[list[str]] = Field(default=UNSET, alias="Values")
    """The host names. The maximum length of each string is 128 characters. The comparison is case insensitive. The
    following wildcard characters are supported: * (matches 0 or more characters) and ? (matches exactly 1 character).
    You must include at least one "." character. You can include only alphabetical characters after the final "."
    character. If you specify multiple strings, the condition is satisfied if one of the strings matches the host
    name."""

    regex_values: Optional[list[str]] = Field(default=UNSET, alias="RegexValues")
    """The regular expressions to compare against the host header. The maximum length of each string is 128
    characters."""


class HostHeaderConditionConfigDict(TypedDict):
    values: NotRequired[list[str]]
    regex_values: NotRequired[list[str]]

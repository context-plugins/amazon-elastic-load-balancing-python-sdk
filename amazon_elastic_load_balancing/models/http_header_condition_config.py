from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class HttpHeaderConditionConfig(SdkBaseModel):
    http_header_name: Optional[str] = Field(default=UNSET, alias="HttpHeaderName")
    """The name of the HTTP header field. The maximum length is 40 characters. The header name is case insensitive. The
    allowed characters are specified by RFC 7230. Wildcards are not supported. You can't use an HTTP header condition to
    specify the host header. Instead, use a host condition."""

    values: Optional[list[str]] = Field(default=UNSET, alias="Values")
    """The strings to compare against the value of the HTTP header. The maximum length of each string is 128 characters.
    The comparison strings are case insensitive. The following wildcard characters are supported: * (matches 0 or more
    characters) and ? (matches exactly 1 character). If the same header appears multiple times in the request, we search
    them in order until a match is found. If you specify multiple strings, the condition is satisfied if one of the
    strings matches the value of the HTTP header. To require that all of the strings are a match, create one condition
    per string."""

    regex_values: Optional[list[str]] = Field(default=UNSET, alias="RegexValues")
    """The regular expression to compare against the HTTP header. The maximum length of each string is 128
    characters."""


class HttpHeaderConditionConfigDict(TypedDict):
    http_header_name: NotRequired[str]
    values: NotRequired[list[str]]
    regex_values: NotRequired[list[str]]

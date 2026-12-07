from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_code import StatusCodeOrStr


class RedirectActionConfig(SdkBaseModel):
    protocol: Optional[str] = Field(default=UNSET, alias="Protocol")
    """The protocol. You can specify HTTP, HTTPS, or #{protocol}. You can redirect HTTP to HTTP, HTTP to HTTPS, and
    HTTPS to HTTPS. You can't redirect HTTPS to HTTP."""

    port: Optional[str] = Field(default=UNSET, alias="Port")
    """The port. You can specify a value from 1 to 65535 or #{port}."""

    host: Optional[str] = Field(default=UNSET, alias="Host")
    """The hostname. This component is not percent-encoded. The hostname can contain #{host}."""

    path: Optional[str] = Field(default=UNSET, alias="Path")
    """The absolute path, starting with the leading "/". This component is not percent-encoded. The path can contain
    #{host}, #{path}, and #{port}."""

    query: Optional[str] = Field(default=UNSET, alias="Query")
    """The query parameters, URL-encoded when necessary, but not percent-encoded. Do not include the leading "?", as it
    is automatically added. You can specify any of the reserved keywords."""

    status_code: StatusCodeOrStr = Field(alias="StatusCode")
    """The HTTP redirect code. The redirect is either permanent (HTTP 301) or temporary (HTTP 302)."""


class RedirectActionConfigDict(TypedDict):
    protocol: NotRequired[str]
    port: NotRequired[str]
    host: NotRequired[str]
    path: NotRequired[str]
    query: NotRequired[str]
    status_code: StatusCodeOrStr

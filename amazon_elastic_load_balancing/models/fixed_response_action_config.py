from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FixedResponseActionConfig(SdkBaseModel):
    message_body: Optional[str] = Field(default=UNSET, alias="MessageBody")
    """The message."""

    status_code: str = Field(alias="StatusCode")
    """The HTTP response code (2XX, 4XX, or 5XX)."""

    content_type: Optional[str] = Field(default=UNSET, alias="ContentType")
    """The content type. Valid Values: text/plain | text/css | text/html | application/javascript | application/json"""


class FixedResponseActionConfigDict(TypedDict):
    message_body: NotRequired[str]
    status_code: str
    content_type: NotRequired[str]

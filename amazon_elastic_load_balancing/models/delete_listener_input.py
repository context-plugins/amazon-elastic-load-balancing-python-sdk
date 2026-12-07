from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteListenerInput(SdkBaseModel):
    listener_arn: str = Field(alias="ListenerArn")
    """The Amazon Resource Name (ARN) of the listener."""


class DeleteListenerInputDict(TypedDict):
    listener_arn: str

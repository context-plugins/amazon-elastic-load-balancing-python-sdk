from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .listener import Listener, ListenerDict


class CreateListenerOutput(SdkBaseModel):
    listeners: Optional[list[Listener]] = Field(default=UNSET, alias="Listeners")
    """Information about the listener."""


class CreateListenerOutputDict(TypedDict):
    listeners: NotRequired[list[ListenerDict]]

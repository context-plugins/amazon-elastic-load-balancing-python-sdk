from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .listener import Listener, ListenerDict


class ModifyListenerOutput(SdkBaseModel):
    listeners: Optional[list[Listener]] = Field(default=UNSET, alias="Listeners")
    """Information about the modified listener."""


class ModifyListenerOutputDict(TypedDict):
    listeners: NotRequired[list[ListenerDict]]

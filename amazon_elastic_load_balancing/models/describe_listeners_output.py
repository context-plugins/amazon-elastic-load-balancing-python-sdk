from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .listener import Listener, ListenerDict


class DescribeListenersOutput(SdkBaseModel):
    listeners: Optional[list[Listener]] = Field(default=UNSET, alias="Listeners")
    """Information about the listeners."""

    next_marker: Optional[str] = Field(default=UNSET, alias="NextMarker")
    """If there are additional results, this is the marker for the next set of results. Otherwise, this is null."""


class DescribeListenersOutputDict(TypedDict):
    listeners: NotRequired[list[ListenerDict]]
    next_marker: NotRequired[str]

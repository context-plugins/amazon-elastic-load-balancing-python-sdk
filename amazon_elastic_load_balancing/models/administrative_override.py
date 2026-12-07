from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.reason import ReasonOrStr
from .enums.state import StateOrStr


class AdministrativeOverride(SdkBaseModel):
    state: Optional[StateOrStr] = Field(default=UNSET, alias="State")
    """The state of the override."""

    reason: Optional[ReasonOrStr] = Field(default=UNSET, alias="Reason")
    """The reason code for the state."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of the override state that provides additional details."""


class AdministrativeOverrideDict(TypedDict):
    state: NotRequired[StateOrStr]
    reason: NotRequired[ReasonOrStr]
    description: NotRequired[str]

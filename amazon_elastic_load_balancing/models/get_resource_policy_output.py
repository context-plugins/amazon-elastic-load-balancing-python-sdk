from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetResourcePolicyOutput(SdkBaseModel):
    policy: Optional[str] = Field(default=UNSET, alias="Policy")
    """The content of the resource policy."""


class GetResourcePolicyOutputDict(TypedDict):
    policy: NotRequired[str]

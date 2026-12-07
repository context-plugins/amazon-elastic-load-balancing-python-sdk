from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionDeleteListenerRequest(SdkBaseModel):
    action: Literal["DeleteListener"] = Field(default="DeleteListener", alias="Action")
    version: Literal["2015-12-01"] = Field(default="2015-12-01", alias="Version")
    listener_arn: str = Field(alias="ListenerArn")
    """The Amazon Resource Name (ARN) of the listener."""


class ActionDeleteListenerRequestDict(TypedDict):
    action: Literal["DeleteListener"]
    version: Literal["2015-12-01"]
    listener_arn: str

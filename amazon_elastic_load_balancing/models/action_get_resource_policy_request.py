from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionGetResourcePolicyRequest(SdkBaseModel):
    action: Literal["GetResourcePolicy"] = Field(default="GetResourcePolicy", alias="Action")
    version: Literal["2015-12-01"] = Field(default="2015-12-01", alias="Version")
    resource_arn: str = Field(alias="ResourceArn")
    """The Amazon Resource Name (ARN) of the resource."""


class ActionGetResourcePolicyRequestDict(TypedDict):
    action: Literal["GetResourcePolicy"]
    version: Literal["2015-12-01"]
    resource_arn: str

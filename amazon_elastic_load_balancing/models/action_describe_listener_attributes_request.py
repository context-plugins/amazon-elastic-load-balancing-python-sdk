from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionDescribeListenerAttributesRequest(SdkBaseModel):
    action: Literal["DescribeListenerAttributes"] = Field(default="DescribeListenerAttributes", alias="Action")
    version: Literal["2015-12-01"] = Field(default="2015-12-01", alias="Version")
    listener_arn: str = Field(alias="ListenerArn")
    """The Amazon Resource Name (ARN) of the listener."""


class ActionDescribeListenerAttributesRequestDict(TypedDict):
    action: Literal["DescribeListenerAttributes"]
    version: Literal["2015-12-01"]
    listener_arn: str

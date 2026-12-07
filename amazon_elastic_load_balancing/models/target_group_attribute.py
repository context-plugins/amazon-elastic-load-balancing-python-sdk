from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TargetGroupAttribute(SdkBaseModel):
    key: Optional[str] = Field(default=UNSET, alias="Key")
    """The name of the attribute. The following attributes are supported by all load balancers:
    deregistration_delay.timeout_seconds - The amount of time, in seconds, for Elastic Load Balancing to wait before
    changing the state of a deregistering target from draining to unused. The range is 0-3600 seconds. The default value
    is 300 seconds. If the target is a Lambda function, this attribute is not supported. stickiness.enabled - Indicates
    whether target stickiness is enabled. The value is true or false. The default is false. stickiness.type - Indicates
    the type of stickiness. The possible values are:"""

    value: Optional[str] = Field(default=UNSET, alias="Value")
    """The value of the attribute."""


class TargetGroupAttributeDict(TypedDict):
    key: NotRequired[str]
    value: NotRequired[str]

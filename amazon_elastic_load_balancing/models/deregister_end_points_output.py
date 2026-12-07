from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .instance import Instance, InstanceDict


class DeregisterEndPointsOutput(SdkBaseModel):
    instances: Optional[list[Instance]] = Field(default=UNSET, alias="Instances")
    """The remaining instances registered with the load balancer."""


class DeregisterEndPointsOutputDict(TypedDict):
    instances: NotRequired[list[InstanceDict]]

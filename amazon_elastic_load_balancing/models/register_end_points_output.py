from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .instance import Instance, InstanceDict


class RegisterEndPointsOutput(SdkBaseModel):
    instances: Optional[list[Instance]] = Field(default=UNSET, alias="Instances")
    """The updated list of instances for the load balancer."""


class RegisterEndPointsOutputDict(TypedDict):
    instances: NotRequired[list[InstanceDict]]

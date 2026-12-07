from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .instance_state import InstanceState, InstanceStateDict


class DescribeEndPointStateOutput(SdkBaseModel):
    instance_states: Optional[list[InstanceState]] = Field(default=UNSET, alias="InstanceStates")
    """Information about the health of the instances."""


class DescribeEndPointStateOutputDict(TypedDict):
    instance_states: NotRequired[list[InstanceStateDict]]

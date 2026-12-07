from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionDescribeCapacityReservationRequest(SdkBaseModel):
    action: Literal["DescribeCapacityReservation"] = Field(default="DescribeCapacityReservation", alias="Action")
    version: Literal["2015-12-01"] = Field(default="2015-12-01", alias="Version")
    load_balancer_arn: str = Field(alias="LoadBalancerArn")
    """The Amazon Resource Name (ARN) of the load balancer."""


class ActionDescribeCapacityReservationRequestDict(TypedDict):
    action: Literal["DescribeCapacityReservation"]
    version: Literal["2015-12-01"]
    load_balancer_arn: str

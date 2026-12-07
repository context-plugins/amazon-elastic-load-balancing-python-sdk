from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .health_check import HealthCheck, HealthCheckDict


class ActionConfigureHealthCheckRequest(SdkBaseModel):
    action: Literal["ConfigureHealthCheck"] = Field(default="ConfigureHealthCheck", alias="Action")
    version: Literal["2012-06-01"] = Field(default="2012-06-01", alias="Version")
    load_balancer_name: str = Field(alias="LoadBalancerName")
    """The name of the load balancer."""

    health_check: HealthCheck = Field(alias="HealthCheck")


class ActionConfigureHealthCheckRequestDict(TypedDict):
    action: Literal["ConfigureHealthCheck"]
    version: Literal["2012-06-01"]
    load_balancer_name: str
    health_check: HealthCheckDict

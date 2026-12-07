from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .health_check import HealthCheck, HealthCheckDict


class ConfigureHealthCheckInput(SdkBaseModel):
    load_balancer_name: str = Field(alias="LoadBalancerName")
    """The name of the load balancer."""

    health_check: HealthCheck = Field(alias="HealthCheck")


class ConfigureHealthCheckInputDict(TypedDict):
    load_balancer_name: str
    health_check: HealthCheckDict

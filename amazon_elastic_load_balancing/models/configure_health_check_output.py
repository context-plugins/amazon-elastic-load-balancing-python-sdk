from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .health_check import HealthCheck, HealthCheckDict


class ConfigureHealthCheckOutput(SdkBaseModel):
    health_check: Optional[HealthCheck] = Field(default=UNSET, alias="HealthCheck")


class ConfigureHealthCheckOutputDict(TypedDict):
    health_check: NotRequired[HealthCheckDict]

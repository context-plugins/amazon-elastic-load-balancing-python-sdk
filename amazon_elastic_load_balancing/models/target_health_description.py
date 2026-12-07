from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .administrative_override import AdministrativeOverride, AdministrativeOverrideDict
from .anomaly_detection import AnomalyDetection, AnomalyDetectionDict
from .target_description import TargetDescription, TargetDescriptionDict
from .target_health import TargetHealth, TargetHealthDict


class TargetHealthDescription(SdkBaseModel):
    target: Optional[TargetDescription] = Field(default=UNSET, alias="Target")
    health_check_port: Optional[str] = Field(default=UNSET, alias="HealthCheckPort")
    """The port to use to connect with the target."""

    target_health: Optional[TargetHealth] = Field(default=UNSET, alias="TargetHealth")
    anomaly_detection: Optional[AnomalyDetection] = Field(default=UNSET, alias="AnomalyDetection")
    administrative_override: Optional[AdministrativeOverride] = Field(default=UNSET, alias="AdministrativeOverride")


class TargetHealthDescriptionDict(TypedDict):
    target: NotRequired[TargetDescriptionDict]
    health_check_port: NotRequired[str]
    target_health: NotRequired[TargetHealthDict]
    anomaly_detection: NotRequired[AnomalyDetectionDict]
    administrative_override: NotRequired[AdministrativeOverrideDict]

from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.mitigation_in_effect import MitigationInEffectOrStr
from .enums.result import ResultOrStr


class AnomalyDetection(SdkBaseModel):
    result: Optional[ResultOrStr] = Field(default=UNSET, alias="Result")
    """The latest anomaly detection result."""

    mitigation_in_effect: Optional[MitigationInEffectOrStr] = Field(default=UNSET, alias="MitigationInEffect")
    """Indicates whether anomaly mitigation is in progress."""


class AnomalyDetectionDict(TypedDict):
    result: NotRequired[ResultOrStr]
    mitigation_in_effect: NotRequired[MitigationInEffectOrStr]

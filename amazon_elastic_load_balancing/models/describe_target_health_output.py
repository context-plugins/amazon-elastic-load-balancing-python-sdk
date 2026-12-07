from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .target_health_description import TargetHealthDescription, TargetHealthDescriptionDict


class DescribeTargetHealthOutput(SdkBaseModel):
    target_health_descriptions: Optional[list[TargetHealthDescription]] = Field(
        default=UNSET, alias="TargetHealthDescriptions"
    )
    """Information about the health of the targets."""


class DescribeTargetHealthOutputDict(TypedDict):
    target_health_descriptions: NotRequired[list[TargetHealthDescriptionDict]]

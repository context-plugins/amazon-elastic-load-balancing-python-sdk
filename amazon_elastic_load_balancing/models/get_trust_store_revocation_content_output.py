from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetTrustStoreRevocationContentOutput(SdkBaseModel):
    location: Optional[str] = Field(default=UNSET, alias="Location")
    """The revocation files Amazon S3 URI."""


class GetTrustStoreRevocationContentOutputDict(TypedDict):
    location: NotRequired[str]

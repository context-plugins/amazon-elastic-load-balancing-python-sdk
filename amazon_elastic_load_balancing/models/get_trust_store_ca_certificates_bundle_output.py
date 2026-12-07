from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetTrustStoreCaCertificatesBundleOutput(SdkBaseModel):
    location: Optional[str] = Field(default=UNSET, alias="Location")
    """The ca certificate bundles Amazon S3 URI."""


class GetTrustStoreCaCertificatesBundleOutputDict(TypedDict):
    location: NotRequired[str]

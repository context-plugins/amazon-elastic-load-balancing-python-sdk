from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .certificate import Certificate, CertificateDict


class DescribeListenerCertificatesOutput(SdkBaseModel):
    certificates: Optional[list[Certificate]] = Field(default=UNSET, alias="Certificates")
    """Information about the certificates."""

    next_marker: Optional[str] = Field(default=UNSET, alias="NextMarker")
    """If there are additional results, this is the marker for the next set of results. Otherwise, this is null."""


class DescribeListenerCertificatesOutputDict(TypedDict):
    certificates: NotRequired[list[CertificateDict]]
    next_marker: NotRequired[str]

from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .certificate import Certificate, CertificateDict


class AddListenerCertificatesOutput(SdkBaseModel):
    certificates: Optional[list[Certificate]] = Field(default=UNSET, alias="Certificates")
    """Information about the certificates in the certificate list."""


class AddListenerCertificatesOutputDict(TypedDict):
    certificates: NotRequired[list[CertificateDict]]

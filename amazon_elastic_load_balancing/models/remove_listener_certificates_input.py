from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .certificate import Certificate, CertificateDict


class RemoveListenerCertificatesInput(SdkBaseModel):
    listener_arn: str = Field(alias="ListenerArn")
    """The Amazon Resource Name (ARN) of the listener."""

    certificates: list[Certificate] = Field(alias="Certificates")
    """The certificate to remove. You can specify one certificate per call. Set CertificateArn to the certificate ARN
    but do not set IsDefault."""


class RemoveListenerCertificatesInputDict(TypedDict):
    listener_arn: str
    certificates: list[CertificateDict]

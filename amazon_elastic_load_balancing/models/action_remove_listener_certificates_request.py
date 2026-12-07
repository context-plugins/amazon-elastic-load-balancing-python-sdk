from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .certificate import Certificate, CertificateDict


class ActionRemoveListenerCertificatesRequest(SdkBaseModel):
    action: Literal["RemoveListenerCertificates"] = Field(default="RemoveListenerCertificates", alias="Action")
    version: Literal["2015-12-01"] = Field(default="2015-12-01", alias="Version")
    listener_arn: str = Field(alias="ListenerArn")
    """The Amazon Resource Name (ARN) of the listener."""

    certificates: list[Certificate] = Field(alias="Certificates")
    """The certificate to remove. You can specify one certificate per call. Set CertificateArn to the certificate ARN
    but do not set IsDefault."""


class ActionRemoveListenerCertificatesRequestDict(TypedDict):
    action: Literal["RemoveListenerCertificates"]
    version: Literal["2015-12-01"]
    listener_arn: str
    certificates: list[CertificateDict]

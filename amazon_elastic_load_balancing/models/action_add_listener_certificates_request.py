from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .certificate import Certificate, CertificateDict


class ActionAddListenerCertificatesRequest(SdkBaseModel):
    action: Literal["AddListenerCertificates"] = Field(default="AddListenerCertificates", alias="Action")
    version: Literal["2015-12-01"] = Field(default="2015-12-01", alias="Version")
    listener_arn: str = Field(alias="ListenerArn")
    """The Amazon Resource Name (ARN) of the listener."""

    certificates: list[Certificate] = Field(alias="Certificates")
    """The certificate to add. You can specify one certificate per call. Set CertificateArn to the certificate ARN but
    do not set IsDefault."""


class ActionAddListenerCertificatesRequestDict(TypedDict):
    action: Literal["AddListenerCertificates"]
    version: Literal["2015-12-01"]
    listener_arn: str
    certificates: list[CertificateDict]

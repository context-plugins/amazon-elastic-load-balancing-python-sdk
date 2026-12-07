from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Certificate(SdkBaseModel):
    certificate_arn: Optional[str] = Field(default=UNSET, alias="CertificateArn")
    """The Amazon Resource Name (ARN) of the certificate."""

    is_default: Optional[bool] = Field(default=UNSET, alias="IsDefault")
    """Indicates whether the certificate is the default certificate. Do not set this value when specifying a certificate
    as an input. This value is not included in the output when describing a listener, but is included when describing
    listener certificates."""


class CertificateDict(TypedDict):
    certificate_arn: NotRequired[str]
    is_default: NotRequired[bool]

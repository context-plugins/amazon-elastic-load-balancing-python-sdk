from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionGetTrustStoreCaCertificatesBundleRequest(SdkBaseModel):
    action: Literal["GetTrustStoreCaCertificatesBundle"] = Field(
        default="GetTrustStoreCaCertificatesBundle", alias="Action"
    )
    version: Literal["2015-12-01"] = Field(default="2015-12-01", alias="Version")
    trust_store_arn: str = Field(alias="TrustStoreArn")
    """The Amazon Resource Name (ARN) of the trust store."""


class ActionGetTrustStoreCaCertificatesBundleRequestDict(TypedDict):
    action: Literal["GetTrustStoreCaCertificatesBundle"]
    version: Literal["2015-12-01"]
    trust_store_arn: str

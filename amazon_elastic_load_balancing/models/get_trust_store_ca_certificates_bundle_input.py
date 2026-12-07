from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetTrustStoreCaCertificatesBundleInput(SdkBaseModel):
    trust_store_arn: str = Field(alias="TrustStoreArn")
    """The Amazon Resource Name (ARN) of the trust store."""


class GetTrustStoreCaCertificatesBundleInputDict(TypedDict):
    trust_store_arn: str

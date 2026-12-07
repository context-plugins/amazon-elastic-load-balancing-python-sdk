from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionGetTrustStoreRevocationContentRequest(SdkBaseModel):
    action: Literal["GetTrustStoreRevocationContent"] = Field(default="GetTrustStoreRevocationContent", alias="Action")
    version: Literal["2015-12-01"] = Field(default="2015-12-01", alias="Version")
    trust_store_arn: str = Field(alias="TrustStoreArn")
    """The Amazon Resource Name (ARN) of the trust store."""

    revocation_id: int = Field(alias="RevocationId")
    """The revocation ID of the revocation file."""


class ActionGetTrustStoreRevocationContentRequestDict(TypedDict):
    action: Literal["GetTrustStoreRevocationContent"]
    version: Literal["2015-12-01"]
    trust_store_arn: str
    revocation_id: int

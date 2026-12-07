from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetTrustStoreRevocationContentInput(SdkBaseModel):
    trust_store_arn: str = Field(alias="TrustStoreArn")
    """The Amazon Resource Name (ARN) of the trust store."""

    revocation_id: int = Field(alias="RevocationId")
    """The revocation ID of the revocation file."""


class GetTrustStoreRevocationContentInputDict(TypedDict):
    trust_store_arn: str
    revocation_id: int

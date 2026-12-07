from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class RemoveTrustStoreRevocationsInput(SdkBaseModel):
    trust_store_arn: str = Field(alias="TrustStoreArn")
    """The Amazon Resource Name (ARN) of the trust store."""

    revocation_ids: list[int] = Field(alias="RevocationIds")
    """The revocation IDs of the revocation files you want to remove."""


class RemoveTrustStoreRevocationsInputDict(TypedDict):
    trust_store_arn: str
    revocation_ids: list[int]

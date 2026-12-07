from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .trust_store_revocation import TrustStoreRevocation, TrustStoreRevocationDict


class AddTrustStoreRevocationsOutput(SdkBaseModel):
    trust_store_revocations: Optional[list[TrustStoreRevocation]] = Field(default=UNSET, alias="TrustStoreRevocations")
    """Information about the revocation file added to the trust store."""


class AddTrustStoreRevocationsOutputDict(TypedDict):
    trust_store_revocations: NotRequired[list[TrustStoreRevocationDict]]

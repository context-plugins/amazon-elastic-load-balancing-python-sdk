from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .describe_trust_store_revocation import DescribeTrustStoreRevocation, DescribeTrustStoreRevocationDict


class DescribeTrustStoreRevocationsOutput(SdkBaseModel):
    trust_store_revocations: Optional[list[DescribeTrustStoreRevocation]] = Field(
        default=UNSET, alias="TrustStoreRevocations"
    )
    """Information about the revocation file in the trust store."""

    next_marker: Optional[str] = Field(default=UNSET, alias="NextMarker")
    """If there are additional results, this is the marker for the next set of results. Otherwise, this is null."""


class DescribeTrustStoreRevocationsOutputDict(TypedDict):
    trust_store_revocations: NotRequired[list[DescribeTrustStoreRevocationDict]]
    next_marker: NotRequired[str]

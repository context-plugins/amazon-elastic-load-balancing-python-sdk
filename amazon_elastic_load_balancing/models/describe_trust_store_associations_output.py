from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .trust_store_association import TrustStoreAssociation, TrustStoreAssociationDict


class DescribeTrustStoreAssociationsOutput(SdkBaseModel):
    trust_store_associations: Optional[list[TrustStoreAssociation]] = Field(
        default=UNSET, alias="TrustStoreAssociations"
    )
    """Information about the resources the trust store is associated to."""

    next_marker: Optional[str] = Field(default=UNSET, alias="NextMarker")
    """If there are additional results, this is the marker for the next set of results. Otherwise, this is null."""


class DescribeTrustStoreAssociationsOutputDict(TypedDict):
    trust_store_associations: NotRequired[list[TrustStoreAssociationDict]]
    next_marker: NotRequired[str]

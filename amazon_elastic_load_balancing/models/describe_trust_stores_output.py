from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .trust_store import TrustStore, TrustStoreDict


class DescribeTrustStoresOutput(SdkBaseModel):
    trust_stores: Optional[list[TrustStore]] = Field(default=UNSET, alias="TrustStores")
    """Information about the trust stores."""

    next_marker: Optional[str] = Field(default=UNSET, alias="NextMarker")
    """If there are additional results, this is the marker for the next set of results. Otherwise, this is null."""


class DescribeTrustStoresOutputDict(TypedDict):
    trust_stores: NotRequired[list[TrustStoreDict]]
    next_marker: NotRequired[str]

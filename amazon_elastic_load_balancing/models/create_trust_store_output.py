from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .trust_store import TrustStore, TrustStoreDict


class CreateTrustStoreOutput(SdkBaseModel):
    trust_stores: Optional[list[TrustStore]] = Field(default=UNSET, alias="TrustStores")
    """Information about the trust store created."""


class CreateTrustStoreOutputDict(TypedDict):
    trust_stores: NotRequired[list[TrustStoreDict]]

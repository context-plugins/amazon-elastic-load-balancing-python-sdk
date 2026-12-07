from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .trust_store import TrustStore, TrustStoreDict


class ModifyTrustStoreOutput(SdkBaseModel):
    trust_stores: Optional[list[TrustStore]] = Field(default=UNSET, alias="TrustStores")
    """Information about the modified trust store."""


class ModifyTrustStoreOutputDict(TypedDict):
    trust_stores: NotRequired[list[TrustStoreDict]]

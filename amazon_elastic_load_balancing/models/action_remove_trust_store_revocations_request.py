from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionRemoveTrustStoreRevocationsRequest(SdkBaseModel):
    action: Literal["RemoveTrustStoreRevocations"] = Field(default="RemoveTrustStoreRevocations", alias="Action")
    version: Literal["2015-12-01"] = Field(default="2015-12-01", alias="Version")
    trust_store_arn: str = Field(alias="TrustStoreArn")
    """The Amazon Resource Name (ARN) of the trust store."""

    revocation_ids: list[int] = Field(alias="RevocationIds")
    """The revocation IDs of the revocation files you want to remove."""


class ActionRemoveTrustStoreRevocationsRequestDict(TypedDict):
    action: Literal["RemoveTrustStoreRevocations"]
    version: Literal["2015-12-01"]
    trust_store_arn: str
    revocation_ids: list[int]

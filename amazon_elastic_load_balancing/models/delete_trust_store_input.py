from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteTrustStoreInput(SdkBaseModel):
    trust_store_arn: str = Field(alias="TrustStoreArn")
    """The Amazon Resource Name (ARN) of the trust store."""


class DeleteTrustStoreInputDict(TypedDict):
    trust_store_arn: str

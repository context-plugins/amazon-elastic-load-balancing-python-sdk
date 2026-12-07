from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteSharedTrustStoreAssociationInput(SdkBaseModel):
    trust_store_arn: str = Field(alias="TrustStoreArn")
    """The Amazon Resource Name (ARN) of the trust store."""

    resource_arn: str = Field(alias="ResourceArn")
    """The Amazon Resource Name (ARN) of the resource."""


class DeleteSharedTrustStoreAssociationInputDict(TypedDict):
    trust_store_arn: str
    resource_arn: str

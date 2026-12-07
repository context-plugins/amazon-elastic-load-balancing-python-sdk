from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionDeleteSharedTrustStoreAssociationRequest(SdkBaseModel):
    action: Literal["DeleteSharedTrustStoreAssociation"] = Field(
        default="DeleteSharedTrustStoreAssociation", alias="Action"
    )
    version: Literal["2015-12-01"] = Field(default="2015-12-01", alias="Version")
    trust_store_arn: str = Field(alias="TrustStoreArn")
    """The Amazon Resource Name (ARN) of the trust store."""

    resource_arn: str = Field(alias="ResourceArn")
    """The Amazon Resource Name (ARN) of the resource."""


class ActionDeleteSharedTrustStoreAssociationRequestDict(TypedDict):
    action: Literal["DeleteSharedTrustStoreAssociation"]
    version: Literal["2015-12-01"]
    trust_store_arn: str
    resource_arn: str

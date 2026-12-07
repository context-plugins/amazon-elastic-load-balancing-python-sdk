from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionDescribeTrustStoreRevocationsRequest(SdkBaseModel):
    action: Literal["DescribeTrustStoreRevocations"] = Field(default="DescribeTrustStoreRevocations", alias="Action")
    version: Literal["2015-12-01"] = Field(default="2015-12-01", alias="Version")
    trust_store_arn: str = Field(alias="TrustStoreArn")
    """The Amazon Resource Name (ARN) of the trust store."""

    revocation_ids: Optional[list[int]] = Field(default=UNSET, alias="RevocationIds")
    """The revocation IDs of the revocation files you want to describe."""

    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """The marker for the next set of results. (You received this marker from a previous call.)"""

    page_size: Optional[int] = Field(default=UNSET, alias="PageSize")
    """The maximum number of results to return with this call."""


class ActionDescribeTrustStoreRevocationsRequestDict(TypedDict):
    action: Literal["DescribeTrustStoreRevocations"]
    version: Literal["2015-12-01"]
    trust_store_arn: str
    revocation_ids: NotRequired[list[int]]
    marker: NotRequired[str]
    page_size: NotRequired[int]

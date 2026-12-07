from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionDescribeTrustStoreAssociationsRequest(SdkBaseModel):
    action: Literal["DescribeTrustStoreAssociations"] = Field(default="DescribeTrustStoreAssociations", alias="Action")
    version: Literal["2015-12-01"] = Field(default="2015-12-01", alias="Version")
    trust_store_arn: str = Field(alias="TrustStoreArn")
    """The Amazon Resource Name (ARN) of the trust store."""

    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """The marker for the next set of results. (You received this marker from a previous call.)"""

    page_size: Optional[int] = Field(default=UNSET, alias="PageSize")
    """The maximum number of results to return with this call."""


class ActionDescribeTrustStoreAssociationsRequestDict(TypedDict):
    action: Literal["DescribeTrustStoreAssociations"]
    version: Literal["2015-12-01"]
    trust_store_arn: str
    marker: NotRequired[str]
    page_size: NotRequired[int]

from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionDescribeTrustStoresRequest(SdkBaseModel):
    action: Literal["DescribeTrustStores"] = Field(default="DescribeTrustStores", alias="Action")
    version: Literal["2015-12-01"] = Field(default="2015-12-01", alias="Version")
    trust_store_arns: Optional[list[str]] = Field(default=UNSET, alias="TrustStoreArns")
    """The Amazon Resource Name (ARN) of the trust store."""

    names: Optional[list[str]] = Field(default=UNSET, alias="Names")
    """The names of the trust stores."""

    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """The marker for the next set of results. (You received this marker from a previous call.)"""

    page_size: Optional[int] = Field(default=UNSET, alias="PageSize")
    """The maximum number of results to return with this call."""


class ActionDescribeTrustStoresRequestDict(TypedDict):
    action: Literal["DescribeTrustStores"]
    version: Literal["2015-12-01"]
    trust_store_arns: NotRequired[list[str]]
    names: NotRequired[list[str]]
    marker: NotRequired[str]
    page_size: NotRequired[int]

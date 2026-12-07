from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ssl_policy import SslPolicy, SslPolicyDict


class DescribeSslPoliciesOutput(SdkBaseModel):
    ssl_policies: Optional[list[SslPolicy]] = Field(default=UNSET, alias="SslPolicies")
    """Information about the security policies."""

    next_marker: Optional[str] = Field(default=UNSET, alias="NextMarker")
    """If there are additional results, this is the marker for the next set of results. Otherwise, this is null."""


class DescribeSslPoliciesOutputDict(TypedDict):
    ssl_policies: NotRequired[list[SslPolicyDict]]
    next_marker: NotRequired[str]

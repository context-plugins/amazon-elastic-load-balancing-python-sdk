from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .revocation_content import RevocationContent, RevocationContentDict


class ActionAddTrustStoreRevocationsRequest(SdkBaseModel):
    action: Literal["AddTrustStoreRevocations"] = Field(default="AddTrustStoreRevocations", alias="Action")
    version: Literal["2015-12-01"] = Field(default="2015-12-01", alias="Version")
    trust_store_arn: str = Field(alias="TrustStoreArn")
    """The Amazon Resource Name (ARN) of the trust store."""

    revocation_contents: Optional[list[RevocationContent]] = Field(default=UNSET, alias="RevocationContents")
    """The revocation file to add."""


class ActionAddTrustStoreRevocationsRequestDict(TypedDict):
    action: Literal["AddTrustStoreRevocations"]
    version: Literal["2015-12-01"]
    trust_store_arn: str
    revocation_contents: NotRequired[list[RevocationContentDict]]

from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .revocation_content import RevocationContent, RevocationContentDict


class AddTrustStoreRevocationsInput(SdkBaseModel):
    trust_store_arn: str = Field(alias="TrustStoreArn")
    """The Amazon Resource Name (ARN) of the trust store."""

    revocation_contents: Optional[list[RevocationContent]] = Field(default=UNSET, alias="RevocationContents")
    """The revocation file to add."""


class AddTrustStoreRevocationsInputDict(TypedDict):
    trust_store_arn: str
    revocation_contents: NotRequired[list[RevocationContentDict]]

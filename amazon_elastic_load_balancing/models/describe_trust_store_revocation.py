from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.revocation_type import RevocationTypeOrStr


class DescribeTrustStoreRevocation(SdkBaseModel):
    trust_store_arn: Optional[str] = Field(default=UNSET, alias="TrustStoreArn")
    """The Amazon Resource Name (ARN) of the trust store."""

    revocation_id: Optional[int] = Field(default=UNSET, alias="RevocationId")
    """The revocation ID of a revocation file in use."""

    revocation_type: Optional[RevocationTypeOrStr] = Field(default=UNSET, alias="RevocationType")
    """The type of revocation file."""

    number_of_revoked_entries: Optional[int] = Field(default=UNSET, alias="NumberOfRevokedEntries")
    """The number of revoked certificates."""


class DescribeTrustStoreRevocationDict(TypedDict):
    trust_store_arn: NotRequired[str]
    revocation_id: NotRequired[int]
    revocation_type: NotRequired[RevocationTypeOrStr]
    number_of_revoked_entries: NotRequired[int]

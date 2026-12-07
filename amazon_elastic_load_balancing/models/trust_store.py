from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status import StatusOrStr


class TrustStore(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the trust store."""

    trust_store_arn: Optional[str] = Field(default=UNSET, alias="TrustStoreArn")
    """The Amazon Resource Name (ARN) of the trust store."""

    status: Optional[StatusOrStr] = Field(default=UNSET, alias="Status")
    """The current status of the trust store."""

    number_of_ca_certificates: Optional[int] = Field(default=UNSET, alias="NumberOfCaCertificates")
    """The number of ca certificates in the trust store."""

    total_revoked_entries: Optional[int] = Field(default=UNSET, alias="TotalRevokedEntries")
    """The number of revoked certificates in the trust store."""


class TrustStoreDict(TypedDict):
    name: NotRequired[str]
    trust_store_arn: NotRequired[str]
    status: NotRequired[StatusOrStr]
    number_of_ca_certificates: NotRequired[int]
    total_revoked_entries: NotRequired[int]

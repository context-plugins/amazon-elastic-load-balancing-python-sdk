from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.advertise_trust_store_ca_names import AdvertiseTrustStoreCaNamesOrStr
from .enums.trust_store_association_status import TrustStoreAssociationStatusOrStr


class MutualAuthenticationAttributes(SdkBaseModel):
    mode: Optional[str] = Field(default=UNSET, alias="Mode")
    """The client certificate handling method. Options are off, passthrough or verify. The default value is off."""

    trust_store_arn: Optional[str] = Field(default=UNSET, alias="TrustStoreArn")
    """The Amazon Resource Name (ARN) of the trust store."""

    ignore_client_certificate_expiry: Optional[bool] = Field(default=UNSET, alias="IgnoreClientCertificateExpiry")
    """Indicates whether expired client certificates are ignored."""

    trust_store_association_status: Optional[TrustStoreAssociationStatusOrStr] = Field(
        default=UNSET, alias="TrustStoreAssociationStatus"
    )
    """Indicates a shared trust stores association status."""

    advertise_trust_store_ca_names: Optional[AdvertiseTrustStoreCaNamesOrStr] = Field(
        default=UNSET, alias="AdvertiseTrustStoreCaNames"
    )
    """Indicates whether trust store CA certificate names are advertised."""


class MutualAuthenticationAttributesDict(TypedDict):
    mode: NotRequired[str]
    trust_store_arn: NotRequired[str]
    ignore_client_certificate_expiry: NotRequired[bool]
    trust_store_association_status: NotRequired[TrustStoreAssociationStatusOrStr]
    advertise_trust_store_ca_names: NotRequired[AdvertiseTrustStoreCaNamesOrStr]

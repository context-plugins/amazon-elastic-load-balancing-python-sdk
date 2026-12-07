from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.ip_address_type_dualstackwithoutpublicipv4 import IpAddressTypeDualstackwithoutpublicipv4OrStr


class SetIpAddressTypeOutput(SdkBaseModel):
    ip_address_type: Optional[IpAddressTypeDualstackwithoutpublicipv4OrStr] = Field(
        default=UNSET, alias="IpAddressType"
    )
    """The IP address type."""


class SetIpAddressTypeOutputDict(TypedDict):
    ip_address_type: NotRequired[IpAddressTypeDualstackwithoutpublicipv4OrStr]

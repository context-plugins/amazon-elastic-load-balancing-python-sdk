from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.format import FormatOrStr


class JwtValidationActionAdditionalClaim(SdkBaseModel):
    format: FormatOrStr = Field(alias="Format")
    """The format of the claim value."""

    name: str = Field(alias="Name")
    """The name of the claim. You can't specify exp, iss, nbf, or iat because we validate them by default."""

    values: list[str] = Field(alias="Values")
    """The claim value. The maximum size of the list is 10. Each value can be up to 256 characters in length. If the
    format is space-separated-values, the values can't include spaces."""


class JwtValidationActionAdditionalClaimDict(TypedDict):
    format: FormatOrStr
    name: str
    values: list[str]

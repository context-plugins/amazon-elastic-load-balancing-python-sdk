from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .jwt_validation_action_additional_claim import (
    JwtValidationActionAdditionalClaim,
    JwtValidationActionAdditionalClaimDict,
)


class JwtValidationActionConfig(SdkBaseModel):
    jwks_endpoint: str = Field(alias="JwksEndpoint")
    """The JSON Web Key Set (JWKS) endpoint. This endpoint contains JSON Web Keys (JWK) that are used to validate
    signatures from the provider. This must be a full URL, including the HTTPS protocol, the domain, and the path. The
    maximum length is 256 characters."""

    issuer: str = Field(alias="Issuer")
    """The issuer of the JWT. The maximum length is 256 characters."""

    additional_claims: Optional[list[JwtValidationActionAdditionalClaim]] = Field(
        default=UNSET, alias="AdditionalClaims"
    )
    """Additional claims to validate. The maximum size of the list is 10. We validate the exp, iss, nbf, and iat claims
    by default."""


class JwtValidationActionConfigDict(TypedDict):
    jwks_endpoint: str
    issuer: str
    additional_claims: NotRequired[list[JwtValidationActionAdditionalClaimDict]]

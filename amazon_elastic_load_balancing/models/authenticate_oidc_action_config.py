from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.on_unauthenticated_request import OnUnauthenticatedRequestOrStr


class AuthenticateOidcActionConfig(SdkBaseModel):
    issuer: str = Field(alias="Issuer")
    """The OIDC issuer identifier of the IdP. This must be a full URL, including the HTTPS protocol, the domain, and the
    path."""

    authorization_endpoint: str = Field(alias="AuthorizationEndpoint")
    """The authorization endpoint of the IdP. This must be a full URL, including the HTTPS protocol, the domain, and the
    path."""

    token_endpoint: str = Field(alias="TokenEndpoint")
    """The token endpoint of the IdP. This must be a full URL, including the HTTPS protocol, the domain, and the
    path."""

    user_info_endpoint: str = Field(alias="UserInfoEndpoint")
    """The user info endpoint of the IdP. This must be a full URL, including the HTTPS protocol, the domain, and the
    path."""

    client_id: str = Field(alias="ClientId")
    """The OAuth 2.0 client identifier."""

    client_secret: Optional[str] = Field(default=UNSET, alias="ClientSecret")
    """The OAuth 2.0 client secret. This parameter is required if you are creating a rule. If you are modifying a rule,
    you can omit this parameter if you set UseExistingClientSecret to true."""

    session_cookie_name: Optional[str] = Field(default=UNSET, alias="SessionCookieName")
    """The name of the cookie used to maintain session information. The default is AWSELBAuthSessionCookie."""

    scope: Optional[str] = Field(default=UNSET, alias="Scope")
    """The set of user claims to be requested from the IdP. The default is openid. To verify which scope values your IdP
    supports and how to separate multiple values, see the documentation for your IdP."""

    session_timeout: Optional[int] = Field(default=UNSET, alias="SessionTimeout")
    """The maximum duration of the authentication session, in seconds. The default is 604800 seconds (7 days)."""

    authentication_request_extra_params: Optional[dict[str, str]] = Field(
        default=UNSET, alias="AuthenticationRequestExtraParams"
    )
    """The query parameters (up to 10) to include in the redirect request to the authorization endpoint."""

    on_unauthenticated_request: Optional[OnUnauthenticatedRequestOrStr] = Field(
        default=UNSET, alias="OnUnauthenticatedRequest"
    )
    """The behavior if the user is not authenticated. The following are possible values: deny - Return an HTTP 401
    Unauthorized error. allow - Allow the request to be forwarded to the target. authenticate - Redirect the request to
    the IdP authorization endpoint. This is the default value."""

    use_existing_client_secret: Optional[bool] = Field(default=UNSET, alias="UseExistingClientSecret")
    """Indicates whether to use the existing client secret when modifying a rule. If you are creating a rule, you can
    omit this parameter or set it to false."""


class AuthenticateOidcActionConfigDict(TypedDict):
    issuer: str
    authorization_endpoint: str
    token_endpoint: str
    user_info_endpoint: str
    client_id: str
    client_secret: NotRequired[str]
    session_cookie_name: NotRequired[str]
    scope: NotRequired[str]
    session_timeout: NotRequired[int]
    authentication_request_extra_params: NotRequired[dict[str, str]]
    on_unauthenticated_request: NotRequired[OnUnauthenticatedRequestOrStr]
    use_existing_client_secret: NotRequired[bool]

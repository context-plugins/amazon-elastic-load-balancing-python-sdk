from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.on_unauthenticated_request import OnUnauthenticatedRequestOrStr


class AuthenticateCognitoActionConfig(SdkBaseModel):
    user_pool_arn: str = Field(alias="UserPoolArn")
    """The Amazon Resource Name (ARN) of the Amazon Cognito user pool."""

    user_pool_client_id: str = Field(alias="UserPoolClientId")
    """The ID of the Amazon Cognito user pool client."""

    user_pool_domain: str = Field(alias="UserPoolDomain")
    """The domain prefix or fully-qualified domain name of the Amazon Cognito user pool."""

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


class AuthenticateCognitoActionConfigDict(TypedDict):
    user_pool_arn: str
    user_pool_client_id: str
    user_pool_domain: str
    session_cookie_name: NotRequired[str]
    scope: NotRequired[str]
    session_timeout: NotRequired[int]
    authentication_request_extra_params: NotRequired[dict[str, str]]
    on_unauthenticated_request: NotRequired[OnUnauthenticatedRequestOrStr]

from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .authenticate_cognito_action_config import AuthenticateCognitoActionConfig, AuthenticateCognitoActionConfigDict
from .authenticate_oidc_action_config import AuthenticateOidcActionConfig, AuthenticateOidcActionConfigDict
from .enums.type import TypeOrStr
from .fixed_response_action_config import FixedResponseActionConfig, FixedResponseActionConfigDict
from .forward_action_config import ForwardActionConfig, ForwardActionConfigDict
from .jwt_validation_action_config import JwtValidationActionConfig, JwtValidationActionConfigDict
from .redirect_action_config import RedirectActionConfig, RedirectActionConfigDict


class Action(SdkBaseModel):
    type_: TypeOrStr = Field(alias="Type")
    """The type of action."""

    target_group_arn: Optional[str] = Field(default=UNSET, alias="TargetGroupArn")
    """The Amazon Resource Name (ARN) of the target group. Specify only when Type is forward and you want to route to a
    single target group. To route to multiple target groups, you must use ForwardConfig instead."""

    authenticate_oidc_config: Optional[AuthenticateOidcActionConfig] = Field(
        default=UNSET, alias="AuthenticateOidcConfig"
    )
    authenticate_cognito_config: Optional[AuthenticateCognitoActionConfig] = Field(
        default=UNSET, alias="AuthenticateCognitoConfig"
    )
    order: Optional[int] = Field(default=UNSET, alias="Order")
    """The order for the action. This value is required for rules with multiple actions. The action with the lowest
    value for order is performed first."""

    redirect_config: Optional[RedirectActionConfig] = Field(default=UNSET, alias="RedirectConfig")
    fixed_response_config: Optional[FixedResponseActionConfig] = Field(default=UNSET, alias="FixedResponseConfig")
    forward_config: Optional[ForwardActionConfig] = Field(default=UNSET, alias="ForwardConfig")
    jwt_validation_config: Optional[JwtValidationActionConfig] = Field(default=UNSET, alias="JwtValidationConfig")


class ActionDict(TypedDict):
    type_: TypeOrStr
    target_group_arn: NotRequired[str]
    authenticate_oidc_config: NotRequired[AuthenticateOidcActionConfigDict]
    authenticate_cognito_config: NotRequired[AuthenticateCognitoActionConfigDict]
    order: NotRequired[int]
    redirect_config: NotRequired[RedirectActionConfigDict]
    fixed_response_config: NotRequired[FixedResponseActionConfigDict]
    forward_config: NotRequired[ForwardActionConfigDict]
    jwt_validation_config: NotRequired[JwtValidationActionConfigDict]

from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateLbCookieStickinessPolicyInput(SdkBaseModel):
    load_balancer_name: str = Field(alias="LoadBalancerName")
    """The name of the load balancer."""

    policy_name: str = Field(alias="PolicyName")
    """The name of the policy being created. Policy names must consist of alphanumeric characters and dashes (-). This
    name must be unique within the set of policies for this load balancer."""

    cookie_expiration_period: Optional[int] = Field(default=UNSET, alias="CookieExpirationPeriod")
    """The time period, in seconds, after which the cookie should be considered stale. If you do not specify this
    parameter, the default value is 0, which indicates that the sticky session should last for the duration of the
    browser session."""


class CreateLbCookieStickinessPolicyInputDict(TypedDict):
    load_balancer_name: str
    policy_name: str
    cookie_expiration_period: NotRequired[int]

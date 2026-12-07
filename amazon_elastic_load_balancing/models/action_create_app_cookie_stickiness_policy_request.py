from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionCreateAppCookieStickinessPolicyRequest(SdkBaseModel):
    action: Literal["CreateAppCookieStickinessPolicy"] = Field(
        default="CreateAppCookieStickinessPolicy", alias="Action"
    )
    version: Literal["2012-06-01"] = Field(default="2012-06-01", alias="Version")
    load_balancer_name: str = Field(alias="LoadBalancerName")
    """The name of the load balancer."""

    policy_name: str = Field(alias="PolicyName")
    """The name of the policy being created. Policy names must consist of alphanumeric characters and dashes (-). This
    name must be unique within the set of policies for this load balancer."""

    cookie_name: str = Field(alias="CookieName")
    """The name of the application cookie used for stickiness."""


class ActionCreateAppCookieStickinessPolicyRequestDict(TypedDict):
    action: Literal["CreateAppCookieStickinessPolicy"]
    version: Literal["2012-06-01"]
    load_balancer_name: str
    policy_name: str
    cookie_name: str

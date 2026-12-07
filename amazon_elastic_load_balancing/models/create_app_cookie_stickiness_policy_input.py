from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreateAppCookieStickinessPolicyInput(SdkBaseModel):
    load_balancer_name: str = Field(alias="LoadBalancerName")
    """The name of the load balancer."""

    policy_name: str = Field(alias="PolicyName")
    """The name of the policy being created. Policy names must consist of alphanumeric characters and dashes (-). This
    name must be unique within the set of policies for this load balancer."""

    cookie_name: str = Field(alias="CookieName")
    """The name of the application cookie used for stickiness."""


class CreateAppCookieStickinessPolicyInputDict(TypedDict):
    load_balancer_name: str
    policy_name: str
    cookie_name: str

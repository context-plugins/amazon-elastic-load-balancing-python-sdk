from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.enforce_security_group_inbound_rules_on_private_link_traffic import (
    EnforceSecurityGroupInboundRulesOnPrivateLinkTrafficOrStr,
)


class ActionSetSecurityGroupsRequest(SdkBaseModel):
    action: Literal["SetSecurityGroups"] = Field(default="SetSecurityGroups", alias="Action")
    version: Literal["2015-12-01"] = Field(default="2015-12-01", alias="Version")
    load_balancer_arn: str = Field(alias="LoadBalancerArn")
    """The Amazon Resource Name (ARN) of the load balancer."""

    security_groups: list[str] = Field(alias="SecurityGroups")
    """The IDs of the security groups."""

    enforce_security_group_inbound_rules_on_private_link_traffic: Optional[
        EnforceSecurityGroupInboundRulesOnPrivateLinkTrafficOrStr
    ] = Field(default=UNSET, alias="EnforceSecurityGroupInboundRulesOnPrivateLinkTraffic")
    """Indicates whether to evaluate inbound security group rules for traffic sent to a Network Load Balancer through
    Amazon Web Services PrivateLink. Applies only if the load balancer has an associated security group. The default is
    on."""


class ActionSetSecurityGroupsRequestDict(TypedDict):
    action: Literal["SetSecurityGroups"]
    version: Literal["2015-12-01"]
    load_balancer_arn: str
    security_groups: list[str]
    enforce_security_group_inbound_rules_on_private_link_traffic: NotRequired[
        EnforceSecurityGroupInboundRulesOnPrivateLinkTrafficOrStr
    ]

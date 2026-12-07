from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.enforce_security_group_inbound_rules_on_private_link_traffic_set_security_groups_output import (
    EnforceSecurityGroupInboundRulesOnPrivateLinkTrafficSetSecurityGroupsOutputOrStr,
)


class SetSecurityGroupsOutput(SdkBaseModel):
    security_group_ids: Optional[list[str]] = Field(default=UNSET, alias="SecurityGroupIds")
    """The IDs of the security groups associated with the load balancer."""

    enforce_security_group_inbound_rules_on_private_link_traffic: Optional[
        EnforceSecurityGroupInboundRulesOnPrivateLinkTrafficSetSecurityGroupsOutputOrStr
    ] = Field(default=UNSET, alias="EnforceSecurityGroupInboundRulesOnPrivateLinkTraffic")
    """Indicates whether to evaluate inbound security group rules for traffic sent to a Network Load Balancer through
    Amazon Web Services PrivateLink."""


class SetSecurityGroupsOutputDict(TypedDict):
    security_group_ids: NotRequired[list[str]]
    enforce_security_group_inbound_rules_on_private_link_traffic: NotRequired[
        EnforceSecurityGroupInboundRulesOnPrivateLinkTrafficSetSecurityGroupsOutputOrStr
    ]

from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.health_check_protocol_target_group import HealthCheckProtocolTargetGroupOrStr
from .enums.ip_address_type_elastic_load_balancing_target_groups_api import (
    IpAddressTypeElasticLoadBalancingTargetGroupsApiOrStr,
)
from .enums.protocol_target_group import ProtocolTargetGroupOrStr
from .enums.target_type_target_group import TargetTypeTargetGroupOrStr
from .matcher import Matcher, MatcherDict


class TargetGroup(SdkBaseModel):
    target_group_arn: Optional[str] = Field(default=UNSET, alias="TargetGroupArn")
    """The Amazon Resource Name (ARN) of the target group."""

    target_group_name: Optional[str] = Field(default=UNSET, alias="TargetGroupName")
    """The name of the target group."""

    protocol: Optional[ProtocolTargetGroupOrStr] = Field(default=UNSET, alias="Protocol")
    """The protocol to use for routing traffic to the targets."""

    port: Optional[int] = Field(default=UNSET, alias="Port")
    """The port on which the targets are listening. This parameter is not used if the target is a Lambda function."""

    vpc_id: Optional[str] = Field(default=UNSET, alias="VpcId")
    """The ID of the VPC for the targets."""

    health_check_protocol: Optional[HealthCheckProtocolTargetGroupOrStr] = Field(
        default=UNSET, alias="HealthCheckProtocol"
    )
    """The protocol to use to connect with the target. The GENEVE, TLS, UDP, and TCP_UDP protocols are not supported for
    health checks."""

    health_check_port: Optional[str] = Field(default=UNSET, alias="HealthCheckPort")
    """The port to use to connect with the target."""

    health_check_enabled: Optional[bool] = Field(default=UNSET, alias="HealthCheckEnabled")
    """Indicates whether health checks are enabled."""

    health_check_interval_seconds: Optional[int] = Field(default=UNSET, alias="HealthCheckIntervalSeconds")
    """The approximate amount of time, in seconds, between health checks of an individual target."""

    health_check_timeout_seconds: Optional[int] = Field(default=UNSET, alias="HealthCheckTimeoutSeconds")
    """The amount of time, in seconds, during which no response means a failed health check."""

    healthy_threshold_count: Optional[int] = Field(default=UNSET, alias="HealthyThresholdCount")
    """The number of consecutive health checks successes required before considering an unhealthy target healthy."""

    unhealthy_threshold_count: Optional[int] = Field(default=UNSET, alias="UnhealthyThresholdCount")
    """The number of consecutive health check failures required before considering the target unhealthy."""

    health_check_path: Optional[str] = Field(default=UNSET, alias="HealthCheckPath")
    """The destination for health checks on the targets."""

    matcher: Optional[Matcher] = Field(default=UNSET, alias="Matcher")
    load_balancer_arns: Optional[list[str]] = Field(default=UNSET, alias="LoadBalancerArns")
    """The Amazon Resource Name (ARN) of the load balancer that routes traffic to this target group. You can use each
    target group with only one load balancer."""

    target_type: Optional[TargetTypeTargetGroupOrStr] = Field(default=UNSET, alias="TargetType")
    """The type of target that you must specify when registering targets with this target group. The possible values are
    instance (register targets by instance ID), ip (register targets by IP address), lambda (register a single Lambda
    function as a target), or alb (register a single Application Load Balancer as a target)."""

    protocol_version: Optional[str] = Field(default=UNSET, alias="ProtocolVersion")
    """[HTTP/HTTPS protocol] The protocol version. The possible values are GRPC, HTTP1, and HTTP2."""

    ip_address_type: Optional[IpAddressTypeElasticLoadBalancingTargetGroupsApiOrStr] = Field(
        default=UNSET, alias="IpAddressType"
    )
    """The IP address type. The default value is ipv4."""

    target_control_port: Optional[int] = Field(default=UNSET, alias="TargetControlPort")
    """The port on which the target control agent and application load balancer exchange management traffic for the
    target optimizer feature."""


class TargetGroupDict(TypedDict):
    target_group_arn: NotRequired[str]
    target_group_name: NotRequired[str]
    protocol: NotRequired[ProtocolTargetGroupOrStr]
    port: NotRequired[int]
    vpc_id: NotRequired[str]
    health_check_protocol: NotRequired[HealthCheckProtocolTargetGroupOrStr]
    health_check_port: NotRequired[str]
    health_check_enabled: NotRequired[bool]
    health_check_interval_seconds: NotRequired[int]
    health_check_timeout_seconds: NotRequired[int]
    healthy_threshold_count: NotRequired[int]
    unhealthy_threshold_count: NotRequired[int]
    health_check_path: NotRequired[str]
    matcher: NotRequired[MatcherDict]
    load_balancer_arns: NotRequired[list[str]]
    target_type: NotRequired[TargetTypeTargetGroupOrStr]
    protocol_version: NotRequired[str]
    ip_address_type: NotRequired[IpAddressTypeElasticLoadBalancingTargetGroupsApiOrStr]
    target_control_port: NotRequired[int]

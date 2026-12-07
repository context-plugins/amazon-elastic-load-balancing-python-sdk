from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.health_check_protocol import HealthCheckProtocolOrStr
from .enums.ip_address_type_elastic_load_balancing_target_groups_api import (
    IpAddressTypeElasticLoadBalancingTargetGroupsApiOrStr,
)
from .enums.protocol_elastic_load_balancing_target_groups_api import ProtocolElasticLoadBalancingTargetGroupsApiOrStr
from .enums.target_type import TargetTypeOrStr
from .matcher import Matcher, MatcherDict
from .tag_model import TagModel, TagModelDict


class ActionCreateTargetGroupRequest(SdkBaseModel):
    action: Literal["CreateTargetGroup"] = Field(default="CreateTargetGroup", alias="Action")
    version: Literal["2015-12-01"] = Field(default="2015-12-01", alias="Version")
    name: str = Field(alias="Name")
    """The name of the target group. This name must be unique per region per account, can have a maximum of 32
    characters, must contain only alphanumeric characters or hyphens, and must not begin or end with a hyphen."""

    protocol: Optional[ProtocolElasticLoadBalancingTargetGroupsApiOrStr] = Field(default=UNSET, alias="Protocol")
    """The protocol to use for routing traffic to the targets. For Application Load Balancers, the supported protocols
    are HTTP and HTTPS. For Network Load Balancers, the supported protocols are TCP, TLS, UDP, TCP_UDP, QUIC, or
    TCP_QUIC. For Gateway Load Balancers, the supported protocol is GENEVE. A TCP_UDP listener must be associated with a
    TCP_UDP target group. A TCP_QUIC listener must be associated with a TCP_QUIC target group. If the target is a Lambda
    function, this parameter does not apply."""

    protocol_version: Optional[str] = Field(default=UNSET, alias="ProtocolVersion")
    """[HTTP/HTTPS protocol] The protocol version. Specify GRPC to send requests to targets using gRPC. Specify HTTP2 to
    send requests to targets using HTTP/2. The default is HTTP1, which sends requests to targets using HTTP/1.1."""

    port: Optional[int] = Field(default=UNSET, alias="Port")
    """The port on which the targets receive traffic. This port is used unless you specify a port override when
    registering the target. If the target is a Lambda function, this parameter does not apply. If the protocol is
    GENEVE, the supported port is 6081."""

    vpc_id: Optional[str] = Field(default=UNSET, alias="VpcId")
    """The identifier of the virtual private cloud (VPC). If the target is a Lambda function, this parameter does not
    apply. Otherwise, this parameter is required."""

    health_check_protocol: Optional[HealthCheckProtocolOrStr] = Field(default=UNSET, alias="HealthCheckProtocol")
    """The protocol the load balancer uses when performing health checks on targets. For Application Load Balancers, the
    default is HTTP. For Network Load Balancers and Gateway Load Balancers, the default is TCP. The TCP protocol is not
    supported for health checks if the protocol of the target group is HTTP or HTTPS. The GENEVE, TLS, UDP, TCP_UDP,
    QUIC, and TCP_QUIC protocols are not supported for health checks."""

    health_check_port: Optional[str] = Field(default=UNSET, alias="HealthCheckPort")
    """The port the load balancer uses when performing health checks on targets. If the protocol is HTTP, HTTPS, TCP,
    TLS, UDP, TCP_UDP, QUIC, or TCP_QUIC the default is traffic-port, which is the port on which each target receives
    traffic from the load balancer. If the protocol is GENEVE, the default is port 80."""

    health_check_enabled: Optional[bool] = Field(default=UNSET, alias="HealthCheckEnabled")
    """Indicates whether health checks are enabled. If the target type is lambda, health checks are disabled by default
    but can be enabled. If the target type is instance, ip, or alb, health checks are always enabled and can't be
    disabled."""

    health_check_path: Optional[str] = Field(default=UNSET, alias="HealthCheckPath")
    """[HTTP/HTTPS health checks] The destination for health checks on the targets. [HTTP1 or HTTP2 protocol version]
    The ping path. The default is /. [GRPC protocol version] The path of a custom health check method with the format
    /package.service/method. The default is /Amazon Web Services.ALB/healthcheck."""

    health_check_interval_seconds: Optional[int] = Field(default=UNSET, alias="HealthCheckIntervalSeconds")
    """The approximate amount of time, in seconds, between health checks of an individual target. The range is 5-300. If
    the target group protocol is TCP, TLS, UDP, TCP_UDP, QUIC, TCP_QUIC, HTTP or HTTPS, the default is 30 seconds. If
    the target group protocol is GENEVE, the default is 10 seconds. If the target type is lambda, the default is 35
    seconds."""

    health_check_timeout_seconds: Optional[int] = Field(default=UNSET, alias="HealthCheckTimeoutSeconds")
    """The amount of time, in seconds, during which no response from a target means a failed health check. The range is
    2–120 seconds. For target groups with a protocol of HTTP, the default is 6 seconds. For target groups with a
    protocol of TCP, TLS or HTTPS, the default is 10 seconds. For target groups with a protocol of GENEVE, the default
    is 5 seconds. If the target type is lambda, the default is 30 seconds."""

    healthy_threshold_count: Optional[int] = Field(default=UNSET, alias="HealthyThresholdCount")
    """The number of consecutive health check successes required before considering a target healthy. The range is 2-10.
    If the target group protocol is TCP, TCP_UDP, UDP, TLS, HTTP or HTTPS, the default is 5. For target groups with a
    protocol of GENEVE, the default is 5. If the target type is lambda, the default is 5."""

    unhealthy_threshold_count: Optional[int] = Field(default=UNSET, alias="UnhealthyThresholdCount")
    """The number of consecutive health check failures required before considering a target unhealthy. The range is
    2-10. If the target group protocol is TCP, TCP_UDP, UDP, TLS, QUIC, TCP_QUIC, HTTP or HTTPS, the default is 2. For
    target groups with a protocol of GENEVE, the default is 2. If the target type is lambda, the default is 5."""

    matcher: Optional[Matcher] = Field(default=UNSET, alias="Matcher")
    target_type: Optional[TargetTypeOrStr] = Field(default=UNSET, alias="TargetType")
    """The type of target that you must specify when registering targets with this target group. You can't specify
    targets for a target group using more than one target type. instance - Register targets by instance ID. This is the
    default value. ip - Register targets by IP address. You can specify IP addresses from the subnets of the virtual
    private cloud (VPC) for the target group, the RFC 1918 range (10.0.0.0/8, 172.16.0.0/12, and 192.168.0.0/16), and
    the RFC 6598 range (100.64.0.0/10). You can't specify publicly routable IP addresses. lambda - Register a single
    Lambda function as a target. alb - R"""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags to assign to the target group."""

    ip_address_type: Optional[IpAddressTypeElasticLoadBalancingTargetGroupsApiOrStr] = Field(
        default=UNSET, alias="IpAddressType"
    )
    """The IP address type. The default value is ipv4."""

    target_control_port: Optional[int] = Field(default=UNSET, alias="TargetControlPort")
    """The port on which the target control agent and application load balancer exchange management traffic for the
    target optimizer feature."""


class ActionCreateTargetGroupRequestDict(TypedDict):
    action: Literal["CreateTargetGroup"]
    version: Literal["2015-12-01"]
    name: str
    protocol: NotRequired[ProtocolElasticLoadBalancingTargetGroupsApiOrStr]
    protocol_version: NotRequired[str]
    port: NotRequired[int]
    vpc_id: NotRequired[str]
    health_check_protocol: NotRequired[HealthCheckProtocolOrStr]
    health_check_port: NotRequired[str]
    health_check_enabled: NotRequired[bool]
    health_check_path: NotRequired[str]
    health_check_interval_seconds: NotRequired[int]
    health_check_timeout_seconds: NotRequired[int]
    healthy_threshold_count: NotRequired[int]
    unhealthy_threshold_count: NotRequired[int]
    matcher: NotRequired[MatcherDict]
    target_type: NotRequired[TargetTypeOrStr]
    tags: NotRequired[list[TagModelDict]]
    ip_address_type: NotRequired[IpAddressTypeElasticLoadBalancingTargetGroupsApiOrStr]
    target_control_port: NotRequired[int]

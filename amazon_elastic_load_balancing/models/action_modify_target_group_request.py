from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.health_check_protocol_variant_oyapeg import HealthCheckProtocolVariantOyapegOrStr
from .matcher import Matcher, MatcherDict


class ActionModifyTargetGroupRequest(SdkBaseModel):
    action: Literal["ModifyTargetGroup"] = Field(default="ModifyTargetGroup", alias="Action")
    version: Literal["2015-12-01"] = Field(default="2015-12-01", alias="Version")
    target_group_arn: str = Field(alias="TargetGroupArn")
    """The Amazon Resource Name (ARN) of the target group."""

    health_check_protocol: Optional[HealthCheckProtocolVariantOyapegOrStr] = Field(
        default=UNSET, alias="HealthCheckProtocol"
    )
    """The protocol the load balancer uses when performing health checks on targets. For Application Load Balancers, the
    default is HTTP. For Network Load Balancers and Gateway Load Balancers, the default is TCP. The TCP protocol is not
    supported for health checks if the protocol of the target group is HTTP or HTTPS. It is supported for health checks
    only if the protocol of the target group is TCP, TLS, UDP, or TCP_UDP. The GENEVE, TLS, UDP, TCP_UDP, QUIC, and
    TCP_QUIC protocols are not supported for health checks."""

    health_check_port: Optional[str] = Field(default=UNSET, alias="HealthCheckPort")
    """The port the load balancer uses when performing health checks on targets."""

    health_check_path: Optional[str] = Field(default=UNSET, alias="HealthCheckPath")
    """[HTTP/HTTPS health checks] The destination for health checks on the targets. [HTTP1 or HTTP2 protocol version]
    The ping path. The default is /. [GRPC protocol version] The path of a custom health check method with the format
    /package.service/method. The default is /Amazon Web Services.ALB/healthcheck."""

    health_check_enabled: Optional[bool] = Field(default=UNSET, alias="HealthCheckEnabled")
    """Indicates whether health checks are enabled. If the target type is lambda, health checks are disabled by default
    but can be enabled. If the target type is instance, ip, or alb, health checks are always enabled and can't be
    disabled."""

    health_check_interval_seconds: Optional[int] = Field(default=UNSET, alias="HealthCheckIntervalSeconds")
    """The approximate amount of time, in seconds, between health checks of an individual target."""

    health_check_timeout_seconds: Optional[int] = Field(default=UNSET, alias="HealthCheckTimeoutSeconds")
    """[HTTP/HTTPS health checks] The amount of time, in seconds, during which no response means a failed health
    check."""

    healthy_threshold_count: Optional[int] = Field(default=UNSET, alias="HealthyThresholdCount")
    """The number of consecutive health checks successes required before considering an unhealthy target healthy."""

    unhealthy_threshold_count: Optional[int] = Field(default=UNSET, alias="UnhealthyThresholdCount")
    """The number of consecutive health check failures required before considering the target unhealthy."""

    matcher: Optional[Matcher] = Field(default=UNSET, alias="Matcher")


class ActionModifyTargetGroupRequestDict(TypedDict):
    action: Literal["ModifyTargetGroup"]
    version: Literal["2015-12-01"]
    target_group_arn: str
    health_check_protocol: NotRequired[HealthCheckProtocolVariantOyapegOrStr]
    health_check_port: NotRequired[str]
    health_check_path: NotRequired[str]
    health_check_enabled: NotRequired[bool]
    health_check_interval_seconds: NotRequired[int]
    health_check_timeout_seconds: NotRequired[int]
    healthy_threshold_count: NotRequired[int]
    unhealthy_threshold_count: NotRequired[int]
    matcher: NotRequired[MatcherDict]

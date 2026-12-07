from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TargetDescription(SdkBaseModel):
    id: str = Field(alias="Id")
    """The ID of the target. If the target type of the target group is instance, specify an instance ID. If the target
    type is ip, specify an IP address. If the target type is lambda, specify the ARN of the Lambda function. If the
    target type is alb, specify the ARN of the Application Load Balancer target."""

    port: Optional[int] = Field(default=UNSET, alias="Port")
    """The port on which the target is listening. If the target group protocol is GENEVE, the supported port is 6081. If
    the target type is alb, the targeted Application Load Balancer must have at least one listener whose port matches
    the target group port. This parameter is not used if the target is a Lambda function."""

    availability_zone: Optional[str] = Field(default=UNSET, alias="AvailabilityZone")
    """An Availability Zone or all. This determines whether the target receives traffic from the load balancer nodes in
    the specified Availability Zone or from all enabled Availability Zones for the load balancer. For Application Load
    Balancer target groups, the specified Availability Zone value is only applicable when cross-zone load balancing is
    off. Otherwise the parameter is ignored and treated as all. This parameter is not supported if the target type of
    the target group is instance or alb. If the target type is ip and the IP address is in a subnet of the VPC for the
    target group, the Availabili"""

    quic_server_id: Optional[str] = Field(default=UNSET, alias="QuicServerId")
    """The server ID for the targets. This value is required if the protocol is QUIC or TCP_QUIC and can't be used with
    other protocols. The ID consists of the 0x prefix followed by 16 hexadecimal characters. Any letters must be
    lowercase. The value must be unique at the listener level. You can't modify the server ID for a registered target.
    You must deregister the target and then provide a new server ID when you register the target again."""


class TargetDescriptionDict(TypedDict):
    id: str
    port: NotRequired[int]
    availability_zone: NotRequired[str]
    quic_server_id: NotRequired[str]

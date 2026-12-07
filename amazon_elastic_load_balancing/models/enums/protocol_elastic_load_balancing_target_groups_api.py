from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ProtocolElasticLoadBalancingTargetGroupsApi(str, Enum):
    """The protocol to use for routing traffic to the targets. For Application Load Balancers, the supported protocols
    are HTTP and HTTPS. For Network Load Balancers, the supported protocols are TCP, TLS, UDP, TCP_UDP, QUIC, or
    TCP_QUIC. For Gateway Load Balancers, the supported protocol is GENEVE. A TCP_UDP listener must be associated with a
    TCP_UDP target group. A TCP_QUIC listener must be associated with a TCP_QUIC target group. If the target is a Lambda
    function, this parameter does not apply."""

    HTTP = "HTTP"
    HTTPS = "HTTPS"
    TCP = "TCP"
    TLS = "TLS"
    UDP = "UDP"
    TCP_UDP = "TCP_UDP"
    GENEVE = "GENEVE"
    QUIC = "QUIC"
    TCP_QUIC = "TCP_QUIC"

    __str__ = str.__str__


ProtocolElasticLoadBalancingTargetGroupsApiOrStr: TypeAlias = Annotated[
    ProtocolElasticLoadBalancingTargetGroupsApi | str, open_enum_validator(ProtocolElasticLoadBalancingTargetGroupsApi)
]

from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class HealthCheckProtocolTargetGroup(str, Enum):
    """The protocol to use to connect with the target. The GENEVE, TLS, UDP, and TCP_UDP protocols are not supported for
    health checks."""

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


HealthCheckProtocolTargetGroupOrStr: TypeAlias = Annotated[
    HealthCheckProtocolTargetGroup | str, open_enum_validator(HealthCheckProtocolTargetGroup)
]

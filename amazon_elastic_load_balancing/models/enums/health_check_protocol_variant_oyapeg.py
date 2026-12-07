from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class HealthCheckProtocolVariantOyapeg(str, Enum):
    """The protocol the load balancer uses when performing health checks on targets. For Application Load Balancers, the
    default is HTTP. For Network Load Balancers and Gateway Load Balancers, the default is TCP. The TCP protocol is not
    supported for health checks if the protocol of the target group is HTTP or HTTPS. It is supported for health checks
    only if the protocol of the target group is TCP, TLS, UDP, or TCP_UDP. The GENEVE, TLS, UDP, TCP_UDP, QUIC, and
    TCP_QUIC protocols are not supported for health checks."""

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


HealthCheckProtocolVariantOyapegOrStr: TypeAlias = Annotated[
    HealthCheckProtocolVariantOyapeg | str, open_enum_validator(HealthCheckProtocolVariantOyapeg)
]

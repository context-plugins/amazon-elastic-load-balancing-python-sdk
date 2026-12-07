from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ProtocolVariantJjxjhx(str, Enum):
    """The protocol for connections from clients to the load balancer. Application Load Balancers support the HTTP and
    HTTPS protocols. Network Load Balancers support the TCP, TLS, UDP, TCP_UDP, QUIC, and TCP_QUIC protocols. You can’t
    change the protocol to UDP, TCP_UDP, QUIC, or TCP_QUIC if dual-stack mode is enabled. You can't specify a protocol
    for a Gateway Load Balancer."""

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


ProtocolVariantJjxjhxOrStr: TypeAlias = Annotated[
    ProtocolVariantJjxjhx | str, open_enum_validator(ProtocolVariantJjxjhx)
]

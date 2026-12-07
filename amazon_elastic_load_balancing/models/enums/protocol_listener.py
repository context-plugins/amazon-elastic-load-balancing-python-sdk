from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ProtocolListener(str, Enum):
    """The protocol for connections from clients to the load balancer."""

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


ProtocolListenerOrStr: TypeAlias = Annotated[ProtocolListener | str, open_enum_validator(ProtocolListener)]

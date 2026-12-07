from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ProtocolTargetGroup(str, Enum):
    """The protocol to use for routing traffic to the targets."""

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


ProtocolTargetGroupOrStr: TypeAlias = Annotated[ProtocolTargetGroup | str, open_enum_validator(ProtocolTargetGroup)]

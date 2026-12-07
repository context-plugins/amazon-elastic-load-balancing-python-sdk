from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListenerAttribute(SdkBaseModel):
    key: Optional[str] = Field(default=UNSET, alias="Key")
    """The name of the attribute. The following attribute is supported by Network Load Balancers, and Gateway Load
    Balancers. tcp.idle_timeout.seconds - The tcp idle timeout value, in seconds. The valid range is 60-6000 seconds.
    The default is 350 seconds. The following attribute is only supported by Gateway Load Balancers:
    send_tcp_reset.on_idle_timeout.enabled – Specifies whether the Gateway Load Balancer sends a TCP Reset to the sender
    of traffic when a TCP flow's idle timeout expires. This attribute also applies to non-SYN TCP packets received for
    flows that are not in the flow table. The value i"""

    value: Optional[str] = Field(default=UNSET, alias="Value")
    """The value of the attribute."""


class ListenerAttributeDict(TypedDict):
    key: NotRequired[str]
    value: NotRequired[str]

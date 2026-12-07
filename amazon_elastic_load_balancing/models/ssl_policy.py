from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cipher import Cipher, CipherDict


class SslPolicy(SdkBaseModel):
    ssl_protocols: Optional[list[str]] = Field(default=UNSET, alias="SslProtocols")
    """The protocols."""

    ciphers: Optional[list[Cipher]] = Field(default=UNSET, alias="Ciphers")
    """The ciphers."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the policy."""

    supported_load_balancer_types: Optional[list[str]] = Field(default=UNSET, alias="SupportedLoadBalancerTypes")
    """The supported load balancers."""


class SslPolicyDict(TypedDict):
    ssl_protocols: NotRequired[list[str]]
    ciphers: NotRequired[list[CipherDict]]
    name: NotRequired[str]
    supported_load_balancer_types: NotRequired[list[str]]

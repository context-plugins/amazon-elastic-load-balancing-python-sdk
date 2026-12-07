from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .action import Action, ActionDict
from .certificate import Certificate, CertificateDict
from .enums.protocol_listener import ProtocolListenerOrStr
from .mutual_authentication_attributes import MutualAuthenticationAttributes, MutualAuthenticationAttributesDict


class Listener(SdkBaseModel):
    listener_arn: Optional[str] = Field(default=UNSET, alias="ListenerArn")
    """The Amazon Resource Name (ARN) of the listener."""

    load_balancer_arn: Optional[str] = Field(default=UNSET, alias="LoadBalancerArn")
    """The Amazon Resource Name (ARN) of the load balancer."""

    port: Optional[int] = Field(default=UNSET, alias="Port")
    """The port on which the load balancer is listening."""

    protocol: Optional[ProtocolListenerOrStr] = Field(default=UNSET, alias="Protocol")
    """The protocol for connections from clients to the load balancer."""

    certificates: Optional[list[Certificate]] = Field(default=UNSET, alias="Certificates")
    """[HTTPS or TLS listener] The default certificate for the listener."""

    ssl_policy: Optional[str] = Field(default=UNSET, alias="SslPolicy")
    """[HTTPS or TLS listener] The security policy that defines which protocols and ciphers are supported."""

    default_actions: Optional[list[Action]] = Field(default=UNSET, alias="DefaultActions")
    """The default actions for the listener."""

    alpn_policy: Optional[list[str]] = Field(default=UNSET, alias="AlpnPolicy")
    """[TLS listener] The name of the Application-Layer Protocol Negotiation (ALPN) policy."""

    mutual_authentication: Optional[MutualAuthenticationAttributes] = Field(default=UNSET, alias="MutualAuthentication")


class ListenerDict(TypedDict):
    listener_arn: NotRequired[str]
    load_balancer_arn: NotRequired[str]
    port: NotRequired[int]
    protocol: NotRequired[ProtocolListenerOrStr]
    certificates: NotRequired[list[CertificateDict]]
    ssl_policy: NotRequired[str]
    default_actions: NotRequired[list[ActionDict]]
    alpn_policy: NotRequired[list[str]]
    mutual_authentication: NotRequired[MutualAuthenticationAttributesDict]

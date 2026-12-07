from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .action import Action, ActionDict
from .certificate import Certificate, CertificateDict
from .enums.protocol_variant_jjxjhx import ProtocolVariantJjxjhxOrStr
from .mutual_authentication_attributes import MutualAuthenticationAttributes, MutualAuthenticationAttributesDict


class ActionModifyListenerRequest(SdkBaseModel):
    action: Literal["ModifyListener"] = Field(default="ModifyListener", alias="Action")
    version: Literal["2015-12-01"] = Field(default="2015-12-01", alias="Version")
    listener_arn: str = Field(alias="ListenerArn")
    """The Amazon Resource Name (ARN) of the listener."""

    port: Optional[int] = Field(default=UNSET, alias="Port")
    """The port for connections from clients to the load balancer. You can't specify a port for a Gateway Load
    Balancer."""

    protocol: Optional[ProtocolVariantJjxjhxOrStr] = Field(default=UNSET, alias="Protocol")
    """The protocol for connections from clients to the load balancer. Application Load Balancers support the HTTP and
    HTTPS protocols. Network Load Balancers support the TCP, TLS, UDP, TCP_UDP, QUIC, and TCP_QUIC protocols. You can’t
    change the protocol to UDP, TCP_UDP, QUIC, or TCP_QUIC if dual-stack mode is enabled. You can't specify a protocol
    for a Gateway Load Balancer."""

    ssl_policy: Optional[str] = Field(default=UNSET, alias="SslPolicy")
    """[HTTPS and TLS listeners] The security policy that defines which protocols and ciphers are supported. For more
    information, see Security policies in the Application Load Balancers Guide or Security policies in the Network Load
    Balancers Guide."""

    certificates: Optional[list[Certificate]] = Field(default=UNSET, alias="Certificates")
    """[HTTPS and TLS listeners] The default certificate for the listener. You must provide exactly one certificate. Set
    CertificateArn to the certificate ARN but do not set IsDefault."""

    default_actions: Optional[list[Action]] = Field(default=UNSET, alias="DefaultActions")
    """The actions for the default rule."""

    alpn_policy: Optional[list[str]] = Field(default=UNSET, alias="AlpnPolicy")
    """[TLS listeners] The name of the Application-Layer Protocol Negotiation (ALPN) policy. You can specify one policy
    name. The following are the possible values: HTTP1Only HTTP2Only HTTP2Optional HTTP2Preferred None For more
    information, see ALPN policies in the Network Load Balancers Guide."""

    mutual_authentication: Optional[MutualAuthenticationAttributes] = Field(default=UNSET, alias="MutualAuthentication")


class ActionModifyListenerRequestDict(TypedDict):
    action: Literal["ModifyListener"]
    version: Literal["2015-12-01"]
    listener_arn: str
    port: NotRequired[int]
    protocol: NotRequired[ProtocolVariantJjxjhxOrStr]
    ssl_policy: NotRequired[str]
    certificates: NotRequired[list[CertificateDict]]
    default_actions: NotRequired[list[ActionDict]]
    alpn_policy: NotRequired[list[str]]
    mutual_authentication: NotRequired[MutualAuthenticationAttributesDict]

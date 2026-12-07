from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .action import Action, ActionDict
from .certificate import Certificate, CertificateDict
from .enums.protocol import ProtocolOrStr
from .mutual_authentication_attributes import MutualAuthenticationAttributes, MutualAuthenticationAttributesDict
from .tag_model import TagModel, TagModelDict


class ActionCreateListenerRequest(SdkBaseModel):
    action: Literal["CreateListener"] = Field(default="CreateListener", alias="Action")
    version: Literal["2015-12-01"] = Field(default="2015-12-01", alias="Version")
    load_balancer_arn: str = Field(alias="LoadBalancerArn")
    """The Amazon Resource Name (ARN) of the load balancer."""

    protocol: Optional[ProtocolOrStr] = Field(default=UNSET, alias="Protocol")
    """The protocol for connections from clients to the load balancer. For Application Load Balancers, the supported
    protocols are HTTP and HTTPS. For Network Load Balancers, the supported protocols are TCP, TLS, UDP, TCP_UDP, QUIC,
    and TCP_QUIC. You can’t specify the UDP, TCP_UDP, QUIC, or TCP_QUIC protocol if dual-stack mode is enabled. You
    can't specify a protocol for a Gateway Load Balancer."""

    port: Optional[int] = Field(default=UNSET, alias="Port")
    """The port on which the load balancer is listening. You can't specify a port for a Gateway Load Balancer."""

    ssl_policy: Optional[str] = Field(default=UNSET, alias="SslPolicy")
    """[HTTPS and TLS listeners] The security policy that defines which protocols and ciphers are supported. For more
    information, see Security policies in the Application Load Balancers Guide and Security policies in the Network Load
    Balancers Guide."""

    certificates: Optional[list[Certificate]] = Field(default=UNSET, alias="Certificates")
    """[HTTPS and TLS listeners] The default certificate for the listener. You must provide exactly one certificate. Set
    CertificateArn to the certificate ARN but do not set IsDefault."""

    default_actions: list[Action] = Field(alias="DefaultActions")
    """The actions for the default rule."""

    alpn_policy: Optional[list[str]] = Field(default=UNSET, alias="AlpnPolicy")
    """[TLS listeners] The name of the Application-Layer Protocol Negotiation (ALPN) policy. You can specify one policy
    name. The following are the possible values: HTTP1Only HTTP2Only HTTP2Optional HTTP2Preferred None For more
    information, see ALPN policies in the Network Load Balancers Guide."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags to assign to the listener."""

    mutual_authentication: Optional[MutualAuthenticationAttributes] = Field(default=UNSET, alias="MutualAuthentication")


class ActionCreateListenerRequestDict(TypedDict):
    action: Literal["CreateListener"]
    version: Literal["2015-12-01"]
    load_balancer_arn: str
    protocol: NotRequired[ProtocolOrStr]
    port: NotRequired[int]
    ssl_policy: NotRequired[str]
    certificates: NotRequired[list[CertificateDict]]
    default_actions: list[ActionDict]
    alpn_policy: NotRequired[list[str]]
    tags: NotRequired[list[TagModelDict]]
    mutual_authentication: NotRequired[MutualAuthenticationAttributesDict]

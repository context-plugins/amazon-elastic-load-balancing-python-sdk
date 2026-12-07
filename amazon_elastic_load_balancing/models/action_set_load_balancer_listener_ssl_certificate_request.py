from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionSetLoadBalancerListenerSslCertificateRequest(SdkBaseModel):
    action: Literal["SetLoadBalancerListenerSSLCertificate"] = Field(
        default="SetLoadBalancerListenerSSLCertificate", alias="Action"
    )
    version: Literal["2012-06-01"] = Field(default="2012-06-01", alias="Version")
    load_balancer_name: str = Field(alias="LoadBalancerName")
    """The name of the load balancer."""

    load_balancer_port: int = Field(alias="LoadBalancerPort")
    """The port that uses the specified SSL certificate."""

    ssl_certificate_id: str = Field(alias="SSLCertificateId")
    """The Amazon Resource Name (ARN) of the SSL certificate."""


class ActionSetLoadBalancerListenerSslCertificateRequestDict(TypedDict):
    action: Literal["SetLoadBalancerListenerSSLCertificate"]
    version: Literal["2012-06-01"]
    load_balancer_name: str
    load_balancer_port: int
    ssl_certificate_id: str

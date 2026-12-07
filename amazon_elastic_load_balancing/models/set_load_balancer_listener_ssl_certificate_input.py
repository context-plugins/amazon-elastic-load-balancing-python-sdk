from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class SetLoadBalancerListenerSslCertificateInput(SdkBaseModel):
    load_balancer_name: str = Field(alias="LoadBalancerName")
    """The name of the load balancer."""

    load_balancer_port: int = Field(alias="LoadBalancerPort")
    """The port that uses the specified SSL certificate."""

    ssl_certificate_id: str = Field(alias="SSLCertificateId")
    """The Amazon Resource Name (ARN) of the SSL certificate."""


class SetLoadBalancerListenerSslCertificateInputDict(TypedDict):
    load_balancer_name: str
    load_balancer_port: int
    ssl_certificate_id: str

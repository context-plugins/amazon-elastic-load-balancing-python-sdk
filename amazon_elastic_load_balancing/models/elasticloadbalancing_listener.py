from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ElasticloadbalancingListener(SdkBaseModel):
    protocol: str = Field(alias="Protocol")
    """The load balancer transport protocol to use for routing: HTTP, HTTPS, TCP, or SSL."""

    load_balancer_port: int = Field(alias="LoadBalancerPort")
    """The port on which the load balancer is listening. On EC2-VPC, you can specify any port from the range 1-65535. On
    EC2-Classic, you can specify any port from the following list: 25, 80, 443, 465, 587, 1024-65535."""

    instance_protocol: Optional[str] = Field(default=UNSET, alias="InstanceProtocol")
    """The protocol to use for routing traffic to instances: HTTP, HTTPS, TCP, or SSL. If the front-end protocol is TCP
    or SSL, the back-end protocol must be TCP or SSL. If the front-end protocol is HTTP or HTTPS, the back-end protocol
    must be HTTP or HTTPS. If there is another listener with the same InstancePort whose InstanceProtocol is secure,
    (HTTPS or SSL), the listener's InstanceProtocol must also be secure. If there is another listener with the same
    InstancePort whose InstanceProtocol is HTTP or TCP, the listener's InstanceProtocol must be HTTP or TCP."""

    instance_port: int = Field(alias="InstancePort")
    """The port on which the instance is listening."""

    ssl_certificate_id: Optional[str] = Field(default=UNSET, alias="SSLCertificateId")
    """The Amazon Resource Name (ARN) of the server certificate."""


class ElasticloadbalancingListenerDict(TypedDict):
    protocol: str
    load_balancer_port: int
    instance_protocol: NotRequired[str]
    instance_port: int
    ssl_certificate_id: NotRequired[str]

from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class HealthCheck(SdkBaseModel):
    target: str = Field(alias="Target")
    """The instance being checked. The protocol is either TCP, HTTP, HTTPS, or SSL. The range of valid ports is one (1)
    through 65535. TCP is the default, specified as a TCP: port pair, for example "TCP:5000". In this case, a health
    check simply attempts to open a TCP connection to the instance on the specified port. Failure to connect within the
    configured timeout is considered unhealthy. SSL is also specified as SSL: port pair, for example, SSL:5000. For
    HTTP/HTTPS, you must include a ping path in the string. HTTP is specified as a HTTP:port;/;PathToPing; grouping, for
    example "HTTP:80/weather/us/w"""

    interval: int = Field(alias="Interval")
    """The approximate interval, in seconds, between health checks of an individual instance."""

    timeout: int = Field(alias="Timeout")
    """The amount of time, in seconds, during which no response means a failed health check. This value must be less
    than the Interval value."""

    unhealthy_threshold: int = Field(alias="UnhealthyThreshold")
    """The number of consecutive health check failures required before moving the instance to the Unhealthy state."""

    healthy_threshold: int = Field(alias="HealthyThreshold")
    """The number of consecutive health checks successes required before moving the instance to the Healthy state."""


class HealthCheckDict(TypedDict):
    target: str
    interval: int
    timeout: int
    unhealthy_threshold: int
    healthy_threshold: int

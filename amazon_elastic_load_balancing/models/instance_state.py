from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InstanceState(SdkBaseModel):
    instance_id: Optional[str] = Field(default=UNSET, alias="InstanceId")
    """The ID of the instance."""

    state: Optional[str] = Field(default=UNSET, alias="State")
    """The current state of the instance. Valid values: InService | OutOfService | Unknown"""

    reason_code: Optional[str] = Field(default=UNSET, alias="ReasonCode")
    """Information about the cause of OutOfService instances. Specifically, whether the cause is Elastic Load Balancing
    or the instance. Valid values: ELB | Instance | N/A"""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of the instance state. This string can contain one or more of the following messages. N/A A
    transient error occurred. Please try again later. Instance has failed at least the UnhealthyThreshold number of
    health checks consecutively. Instance has not passed the configured HealthyThreshold number of health checks
    consecutively. Instance registration is still in progress. Instance is in the EC2 Availability Zone for which
    LoadBalancer is not configured to route traffic to. Instance is not currently registered with the LoadBalancer.
    Instance deregistration currently in progress. Disa"""


class InstanceStateDict(TypedDict):
    instance_id: NotRequired[str]
    state: NotRequired[str]
    reason_code: NotRequired[str]
    description: NotRequired[str]

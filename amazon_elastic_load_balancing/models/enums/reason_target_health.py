from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ReasonTargetHealth(str, Enum):
    """The reason code. If the target state is healthy, a reason code is not provided. If the target state is initial,
    the reason code can be one of the following values: Elb.RegistrationInProgress - The target is in the process of
    being registered with the load balancer. Elb.InitialHealthChecking - The load balancer is still sending the target
    the minimum number of health checks required to determine its health status. If the target state is unhealthy, the
    reason code can be one of the following values: Target.ResponseCodeMismatch - The health checks did not return an
    expected HTTP code. Target.Time"""

    ELB_REGISTRATION_IN_PROGRESS = "Elb.RegistrationInProgress"
    ELB_INITIAL_HEALTH_CHECKING = "Elb.InitialHealthChecking"
    TARGET_RESPONSE_CODE_MISMATCH = "Target.ResponseCodeMismatch"
    TARGET_TIMEOUT = "Target.Timeout"
    TARGET_FAILED_HEALTH_CHECKS = "Target.FailedHealthChecks"
    TARGET_NOT_REGISTERED = "Target.NotRegistered"
    TARGET_NOT_IN_USE = "Target.NotInUse"
    TARGET_DEREGISTRATION_IN_PROGRESS = "Target.DeregistrationInProgress"
    TARGET_INVALID_STATE = "Target.InvalidState"
    TARGET_IP_UNUSABLE = "Target.IpUnusable"
    TARGET_HEALTH_CHECK_DISABLED = "Target.HealthCheckDisabled"
    ELB_INTERNAL_ERROR = "Elb.InternalError"

    __str__ = str.__str__


ReasonTargetHealthOrStr: TypeAlias = Annotated[ReasonTargetHealth | str, open_enum_validator(ReasonTargetHealth)]

from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DisableAvailabilityZonesForLoadBalancerErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DisableAvailabilityZonesForLoadBalancerError:
    def map(self, status_code: int, content: bytes) -> DisableAvailabilityZonesForLoadBalancerErrorBody:
        match status_code:
            case 400 | 409:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


disable_availability_zones_for_load_balancer_error_mapper: Final[
    ErrorMapper[DisableAvailabilityZonesForLoadBalancerErrorBody]
] = _DisableAvailabilityZonesForLoadBalancerError()

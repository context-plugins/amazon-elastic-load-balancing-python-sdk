from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

EnableAvailabilityZonesForLoadBalancerErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _EnableAvailabilityZonesForLoadBalancerError:
    def map(self, status_code: int, content: bytes) -> EnableAvailabilityZonesForLoadBalancerErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


enable_availability_zones_for_load_balancer_error_mapper: Final[
    ErrorMapper[EnableAvailabilityZonesForLoadBalancerErrorBody]
] = _EnableAvailabilityZonesForLoadBalancerError()

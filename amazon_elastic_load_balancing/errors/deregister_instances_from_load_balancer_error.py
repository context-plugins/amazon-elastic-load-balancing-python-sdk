from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeregisterInstancesFromLoadBalancerErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeregisterInstancesFromLoadBalancerError:
    def map(self, status_code: int, content: bytes) -> DeregisterInstancesFromLoadBalancerErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


deregister_instances_from_load_balancer_error_mapper: Final[
    ErrorMapper[DeregisterInstancesFromLoadBalancerErrorBody]
] = _DeregisterInstancesFromLoadBalancerError()

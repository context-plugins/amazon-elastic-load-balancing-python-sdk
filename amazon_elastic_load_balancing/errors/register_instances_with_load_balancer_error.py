from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

RegisterInstancesWithLoadBalancerErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _RegisterInstancesWithLoadBalancerError:
    def map(self, status_code: int, content: bytes) -> RegisterInstancesWithLoadBalancerErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


register_instances_with_load_balancer_error_mapper: Final[
    ErrorMapper[RegisterInstancesWithLoadBalancerErrorBody]
] = _RegisterInstancesWithLoadBalancerError()

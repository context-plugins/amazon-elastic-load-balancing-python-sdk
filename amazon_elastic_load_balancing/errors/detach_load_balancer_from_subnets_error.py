from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DetachLoadBalancerFromSubnetsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DetachLoadBalancerFromSubnetsError:
    def map(self, status_code: int, content: bytes) -> DetachLoadBalancerFromSubnetsErrorBody:
        match status_code:
            case 400 | 409:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


detach_load_balancer_from_subnets_error_mapper: Final[
    ErrorMapper[DetachLoadBalancerFromSubnetsErrorBody]
] = _DetachLoadBalancerFromSubnetsError()

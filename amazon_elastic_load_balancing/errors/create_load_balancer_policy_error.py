from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateLoadBalancerPolicyErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateLoadBalancerPolicyError:
    def map(self, status_code: int, content: bytes) -> CreateLoadBalancerPolicyErrorBody:
        match status_code:
            case 400 | 409:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_load_balancer_policy_error_mapper: Final[
    ErrorMapper[CreateLoadBalancerPolicyErrorBody]
] = _CreateLoadBalancerPolicyError()

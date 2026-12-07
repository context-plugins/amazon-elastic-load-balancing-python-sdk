from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteLoadBalancerPolicyErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteLoadBalancerPolicyError:
    def map(self, status_code: int, content: bytes) -> DeleteLoadBalancerPolicyErrorBody:
        match status_code:
            case 400 | 409:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_load_balancer_policy_error_mapper: Final[
    ErrorMapper[DeleteLoadBalancerPolicyErrorBody]
] = _DeleteLoadBalancerPolicyError()

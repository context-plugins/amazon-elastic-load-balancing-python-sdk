from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

SetLoadBalancerPoliciesOfListenerErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _SetLoadBalancerPoliciesOfListenerError:
    def map(self, status_code: int, content: bytes) -> SetLoadBalancerPoliciesOfListenerErrorBody:
        match status_code:
            case 400 | 409:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


set_load_balancer_policies_of_listener_error_mapper: Final[
    ErrorMapper[SetLoadBalancerPoliciesOfListenerErrorBody]
] = _SetLoadBalancerPoliciesOfListenerError()

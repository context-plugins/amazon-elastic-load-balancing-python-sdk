from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

SetLoadBalancerPoliciesForBackendServerErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _SetLoadBalancerPoliciesForBackendServerError:
    def map(self, status_code: int, content: bytes) -> SetLoadBalancerPoliciesForBackendServerErrorBody:
        match status_code:
            case 400 | 409:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


set_load_balancer_policies_for_backend_server_error_mapper: Final[
    ErrorMapper[SetLoadBalancerPoliciesForBackendServerErrorBody]
] = _SetLoadBalancerPoliciesForBackendServerError()

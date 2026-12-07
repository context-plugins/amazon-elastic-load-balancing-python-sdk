from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ApplySecurityGroupsToLoadBalancerErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ApplySecurityGroupsToLoadBalancerError:
    def map(self, status_code: int, content: bytes) -> ApplySecurityGroupsToLoadBalancerErrorBody:
        match status_code:
            case 400 | 409:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


apply_security_groups_to_load_balancer_error_mapper: Final[
    ErrorMapper[ApplySecurityGroupsToLoadBalancerErrorBody]
] = _ApplySecurityGroupsToLoadBalancerError()

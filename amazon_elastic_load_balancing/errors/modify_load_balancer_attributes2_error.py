from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ModifyLoadBalancerAttributes2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ModifyLoadBalancerAttributes2Error:
    def map(self, status_code: int, content: bytes) -> ModifyLoadBalancerAttributes2ErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


modify_load_balancer_attributes2_error_mapper: Final[
    ErrorMapper[ModifyLoadBalancerAttributes2ErrorBody]
] = _ModifyLoadBalancerAttributes2Error()

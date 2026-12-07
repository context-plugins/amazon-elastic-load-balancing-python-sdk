from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateLoadBalancerErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateLoadBalancerError:
    def map(self, status_code: int, content: bytes) -> CreateLoadBalancerErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_load_balancer_error_mapper: Final[ErrorMapper[CreateLoadBalancerErrorBody]] = _CreateLoadBalancerError()

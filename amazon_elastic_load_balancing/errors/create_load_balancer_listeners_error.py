from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateLoadBalancerListenersErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateLoadBalancerListenersError:
    def map(self, status_code: int, content: bytes) -> CreateLoadBalancerListenersErrorBody:
        match status_code:
            case 400 | 409:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_load_balancer_listeners_error_mapper: Final[
    ErrorMapper[CreateLoadBalancerListenersErrorBody]
] = _CreateLoadBalancerListenersError()

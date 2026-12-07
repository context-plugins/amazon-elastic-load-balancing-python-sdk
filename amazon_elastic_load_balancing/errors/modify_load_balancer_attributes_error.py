from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ModifyLoadBalancerAttributesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ModifyLoadBalancerAttributesError:
    def map(self, status_code: int, content: bytes) -> ModifyLoadBalancerAttributesErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


modify_load_balancer_attributes_error_mapper: Final[
    ErrorMapper[ModifyLoadBalancerAttributesErrorBody]
] = _ModifyLoadBalancerAttributesError()

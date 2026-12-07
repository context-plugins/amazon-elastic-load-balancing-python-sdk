from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeLoadBalancerAttributesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeLoadBalancerAttributesError:
    def map(self, status_code: int, content: bytes) -> DescribeLoadBalancerAttributesErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_load_balancer_attributes_error_mapper: Final[
    ErrorMapper[DescribeLoadBalancerAttributesErrorBody]
] = _DescribeLoadBalancerAttributesError()

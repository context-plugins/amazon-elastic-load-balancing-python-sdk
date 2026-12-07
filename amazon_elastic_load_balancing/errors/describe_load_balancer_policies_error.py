from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeLoadBalancerPoliciesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeLoadBalancerPoliciesError:
    def map(self, status_code: int, content: bytes) -> DescribeLoadBalancerPoliciesErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_load_balancer_policies_error_mapper: Final[
    ErrorMapper[DescribeLoadBalancerPoliciesErrorBody]
] = _DescribeLoadBalancerPoliciesError()

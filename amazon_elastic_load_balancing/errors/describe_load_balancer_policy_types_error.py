from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeLoadBalancerPolicyTypesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeLoadBalancerPolicyTypesError:
    def map(self, status_code: int, content: bytes) -> DescribeLoadBalancerPolicyTypesErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_load_balancer_policy_types_error_mapper: Final[
    ErrorMapper[DescribeLoadBalancerPolicyTypesErrorBody]
] = _DescribeLoadBalancerPolicyTypesError()

from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeTargetHealth2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeTargetHealth2Error:
    def map(self, status_code: int, content: bytes) -> DescribeTargetHealth2ErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_target_health2_error_mapper: Final[ErrorMapper[DescribeTargetHealth2ErrorBody]] = _DescribeTargetHealth2Error()

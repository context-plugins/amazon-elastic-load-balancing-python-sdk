from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeInstanceHealthErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeInstanceHealthError:
    def map(self, status_code: int, content: bytes) -> DescribeInstanceHealthErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_instance_health_error_mapper: Final[
    ErrorMapper[DescribeInstanceHealthErrorBody]
] = _DescribeInstanceHealthError()

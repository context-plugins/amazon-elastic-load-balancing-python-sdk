from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeTargetGroupsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeTargetGroupsError:
    def map(self, status_code: int, content: bytes) -> DescribeTargetGroupsErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_target_groups_error_mapper: Final[ErrorMapper[DescribeTargetGroupsErrorBody]] = _DescribeTargetGroupsError()

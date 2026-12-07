from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeTargetGroupAttributesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeTargetGroupAttributesError:
    def map(self, status_code: int, content: bytes) -> DescribeTargetGroupAttributesErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_target_group_attributes_error_mapper: Final[
    ErrorMapper[DescribeTargetGroupAttributesErrorBody]
] = _DescribeTargetGroupAttributesError()

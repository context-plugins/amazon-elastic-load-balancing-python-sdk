from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeListenerAttributesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeListenerAttributesError:
    def map(self, status_code: int, content: bytes) -> DescribeListenerAttributesErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_listener_attributes_error_mapper: Final[
    ErrorMapper[DescribeListenerAttributesErrorBody]
] = _DescribeListenerAttributesError()

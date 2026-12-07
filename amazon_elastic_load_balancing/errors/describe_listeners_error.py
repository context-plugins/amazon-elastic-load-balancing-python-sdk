from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeListenersErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeListenersError:
    def map(self, status_code: int, content: bytes) -> DescribeListenersErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_listeners_error_mapper: Final[ErrorMapper[DescribeListenersErrorBody]] = _DescribeListenersError()

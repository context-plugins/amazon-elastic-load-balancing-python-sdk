from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateTargetGroupErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateTargetGroupError:
    def map(self, status_code: int, content: bytes) -> CreateTargetGroupErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_target_group_error_mapper: Final[ErrorMapper[CreateTargetGroupErrorBody]] = _CreateTargetGroupError()

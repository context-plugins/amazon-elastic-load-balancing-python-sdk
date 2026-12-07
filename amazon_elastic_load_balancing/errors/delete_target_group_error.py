from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteTargetGroupErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteTargetGroupError:
    def map(self, status_code: int, content: bytes) -> DeleteTargetGroupErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_target_group_error_mapper: Final[ErrorMapper[DeleteTargetGroupErrorBody]] = _DeleteTargetGroupError()

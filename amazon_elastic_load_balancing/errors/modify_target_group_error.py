from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ModifyTargetGroupErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ModifyTargetGroupError:
    def map(self, status_code: int, content: bytes) -> ModifyTargetGroupErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


modify_target_group_error_mapper: Final[ErrorMapper[ModifyTargetGroupErrorBody]] = _ModifyTargetGroupError()

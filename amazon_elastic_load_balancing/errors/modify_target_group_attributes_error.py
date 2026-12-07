from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ModifyTargetGroupAttributesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ModifyTargetGroupAttributesError:
    def map(self, status_code: int, content: bytes) -> ModifyTargetGroupAttributesErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


modify_target_group_attributes_error_mapper: Final[
    ErrorMapper[ModifyTargetGroupAttributesErrorBody]
] = _ModifyTargetGroupAttributesError()

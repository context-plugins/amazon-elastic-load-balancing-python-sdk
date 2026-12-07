from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

RegisterTargetsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _RegisterTargetsError:
    def map(self, status_code: int, content: bytes) -> RegisterTargetsErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


register_targets_error_mapper: Final[ErrorMapper[RegisterTargetsErrorBody]] = _RegisterTargetsError()

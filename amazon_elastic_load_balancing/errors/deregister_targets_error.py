from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeregisterTargetsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeregisterTargetsError:
    def map(self, status_code: int, content: bytes) -> DeregisterTargetsErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


deregister_targets_error_mapper: Final[ErrorMapper[DeregisterTargetsErrorBody]] = _DeregisterTargetsError()

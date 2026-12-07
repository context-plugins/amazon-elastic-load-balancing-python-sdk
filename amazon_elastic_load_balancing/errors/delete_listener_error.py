from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteListenerErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteListenerError:
    def map(self, status_code: int, content: bytes) -> DeleteListenerErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_listener_error_mapper: Final[ErrorMapper[DeleteListenerErrorBody]] = _DeleteListenerError()

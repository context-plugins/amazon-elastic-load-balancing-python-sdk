from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateListenerErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateListenerError:
    def map(self, status_code: int, content: bytes) -> CreateListenerErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_listener_error_mapper: Final[ErrorMapper[CreateListenerErrorBody]] = _CreateListenerError()

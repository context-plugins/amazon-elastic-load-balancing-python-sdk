from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ModifyListenerErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ModifyListenerError:
    def map(self, status_code: int, content: bytes) -> ModifyListenerErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


modify_listener_error_mapper: Final[ErrorMapper[ModifyListenerErrorBody]] = _ModifyListenerError()

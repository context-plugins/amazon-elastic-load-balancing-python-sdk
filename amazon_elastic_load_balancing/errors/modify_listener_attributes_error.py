from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ModifyListenerAttributesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ModifyListenerAttributesError:
    def map(self, status_code: int, content: bytes) -> ModifyListenerAttributesErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


modify_listener_attributes_error_mapper: Final[
    ErrorMapper[ModifyListenerAttributesErrorBody]
] = _ModifyListenerAttributesError()
